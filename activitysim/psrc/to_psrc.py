"""Convert the ACS Digital Population to ActivitySim placeholder_psrc inputs.

Reads the four Puget Sound county files of the Washington zip and writes
households.csv and persons.csv in the columns the PSRC example reads (MTC Travel
Model One names, renamed by the example's settings):

    households.csv  HHID, MAZ, income, PERSONS, HHT, VEHICL, workers
    persons.csv     PERID, household_id, age, PNUM, sex, pemploy, pstudent, ptype

The PSRC example is a two-zone model: households live in microzones (MAZ), each
inside one travel analysis zone (TAZ). Each household is placed in a TAZ drawn
from its block group's crosswalk shares (block_group_to_taz.csv), then in an MAZ
of that TAZ drawn from the households per MAZ (TOTHH) in the example's
land_use.csv. Both draws are seeded by the household_id, so the same inputs
always give the same zones. Only TAZs in that land_use.csv are kept.

Income moves from release dollars to 2015 dollars and is floored at 0.
Group-quarters residents become one-person households with HHT 0, income 0 and
0 vehicles. pemploy, pstudent and ptype follow the rules in README.md.

Example:
    python to_psrc.py --zip 2024_53_washington.zip \\
        --land-use placeholder_psrc_seattle/data/land_use.csv \\
        --out placeholder_psrc_seattle/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2015 = 237.017
CPI_2024 = 313.689
HOUSEHOLD_COLUMNS = {
    "household_id": str,
    "bg_geoid": str,
    "household_type": str,
    "household_income": "Int64",
    "household_vehicles": "Int64",
    "pums_hht": str,
}
PERSON_COLUMNS = {
    "household_id": str,
    "person_number": int,
    "age": int,
    "gender": str,
    "pums_esr": str,
    "pums_wkhp": "Int64",
    "pums_wkwn": "Int64",
    "pums_schg": str,
}


def read_release(zips: list, counties: set) -> tuple:
    """Households and persons of the counties, from the release's state zips."""
    households, persons = [], []
    for path in zips:
        with zipfile.ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if name[:5] not in counties:
                    continue
                if name.endswith("_households.csv"):
                    households.append(
                        pd.read_csv(
                            z.open(name),
                            usecols=list(HOUSEHOLD_COLUMNS),
                            dtype=HOUSEHOLD_COLUMNS,
                        )
                    )
                elif name.endswith("_persons.csv"):
                    persons.append(
                        pd.read_csv(
                            z.open(name),
                            usecols=list(PERSON_COLUMNS),
                            dtype=PERSON_COLUMNS,
                        )
                    )
    if not households:
        raise SystemExit("no county files of the crosswalk's counties in the zips")
    return pd.concat(households, ignore_index=True), pd.concat(
        persons, ignore_index=True
    )


def uniform(ids: pd.Series, key: str) -> np.ndarray:
    """A number in [0, 1) for each id, fixed by the id and the 16-character key."""
    return pd.util.hash_pandas_object(
        ids, index=False, hash_key=key
    ).to_numpy() / float(2**64)


def draw(
    keys: pd.Series, u: np.ndarray, table: pd.DataFrame, by: str, zone: str
) -> pd.Series:
    """For each row, a zone drawn from the rows of table that share its key.

    keys: the key of each row (e.g. block group); u: its uniform number; table:
    columns by, zone and share, with the shares of each key summing to 1.
    """
    tb = table.sort_values([by, zone]).copy()
    tb["hi"] = tb.groupby(by)["share"].cumsum()
    tb["lo"] = tb["hi"] - tb["share"]
    tb.loc[~tb[by].duplicated(keep="last"), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(keys)), by: keys.to_numpy(), "u": u}
    ).merge(tb[[by, zone, "lo", "hi"]], on=by)
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    out = pd.Series(pd.NA, index=keys.index, dtype="Int64")
    out.iloc[pairs["row"].to_numpy()] = pairs[zone].to_numpy()
    return out


def code_persons(persons: pd.DataFrame) -> pd.DataFrame:
    """pemploy, pstudent and ptype from age and the PUMS work and school codes."""
    age = persons["age"]
    esr = persons["pums_esr"]
    wkhp = persons["pums_wkhp"].fillna(0)
    wkwn = persons["pums_wkwn"].fillna(0)
    enrolled = persons["pums_schg"].notna()

    pemploy = np.select(
        [age < 16, esr.isin(["3", "6"]), (wkhp == 0) | ((wkhp >= 35) & (wkwn >= 31))],
        [4, 3, 1],
        2,
    )
    adult = age >= 16
    full = adult & (pemploy == 1)
    student = adult & ~full & enrolled
    ptype = np.select(
        [
            age < 5,
            age < 16,
            full,
            student & (age <= 18),
            student,
            pemploy == 2,
            age >= 65,
        ],
        [8, 7, 1, 6, 3, 2, 5],
        4,
    )
    pstudent = np.select([np.isin(ptype, [6, 7]), ptype == 3], [1, 2], 3)
    return persons.assign(pemploy=pemploy, pstudent=pstudent, ptype=ptype)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--zip", required=True, nargs="+", help="state zip(s) of a release"
    )
    parser.add_argument(
        "--crosswalk",
        default=os.path.join(HERE, "block_group_to_taz.csv"),
        help="block group -> TAZ shares (default: block_group_to_taz.csv next to this script)",
    )
    parser.add_argument(
        "--land-use",
        required=True,
        help="the example's land_use.csv: its MAZs, their TAZs and households (TOTHH)",
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2015 / CPI_2024,
        help="multiplier from release dollars to 2015 dollars "
        "(default: CPI-U annual average 2015 / 2024 = 237.017 / 313.689)",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the zone draws")
    parser.add_argument(
        "--out", required=True, help="folder for households.csv and persons.csv"
    )
    args = parser.parse_args()

    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    land_use = pd.read_csv(args.land_use, usecols=["MAZ", "TAZ", "TOTHH"])
    households, persons = read_release(args.zip, set(xwalk["bg_geoid"].str[:5]))
    households = households.sort_values("household_id", ignore_index=True)
    households["HHID"] = np.arange(1, len(households) + 1)

    key = f"{args.seed:016d}"[-16:]
    households["TAZ"] = draw(
        households["bg_geoid"],
        uniform(households["household_id"], key),
        xwalk,
        "bg_geoid",
        "TAZ",
    )
    missing = households["TAZ"].isna()
    if missing.any():
        raise SystemExit(
            f"{int(missing.sum()):,} households in block groups missing from the crosswalk, "
            f"e.g. {households.loc[missing, 'bg_geoid'].iloc[0]}"
        )
    households = households[households["TAZ"].isin(set(land_use["TAZ"]))].copy()

    maz = land_use.assign(
        share=land_use["TOTHH"].clip(lower=0)
        / land_use.groupby("TAZ")["TOTHH"].transform(lambda s: s.clip(lower=0).sum())
    )
    maz["share"] = maz["share"].fillna(1 / maz.groupby("TAZ")["MAZ"].transform("size"))
    households["MAZ"] = draw(
        households["TAZ"],
        uniform(households["household_id"], key[1:] + "m"),
        maz,
        "TAZ",
        "MAZ",
    )

    persons = code_persons(persons).merge(
        households[["household_id", "HHID"]], on="household_id", validate="m:1"
    )
    persons = persons.sort_values(["HHID", "person_number"], ignore_index=True)
    persons["PERID"] = np.arange(1, len(persons) + 1)

    gq = households["household_type"] != "household"
    counts = (
        persons.assign(worker=persons["pemploy"].isin([1, 2]))
        .groupby("HHID")
        .agg(PERSONS=("PERID", "size"), workers=("worker", "sum"))
    )
    households = households.join(counts, on="HHID")
    households["income"] = (
        (households["household_income"].clip(lower=0) * args.income_factor)
        .round()
        .astype("Int64")
        .mask(gq, 0)
    )
    households["HHT"] = (
        pd.to_numeric(households["pums_hht"]).fillna(0).astype(int).mask(gq, 0)
    )
    households["VEHICL"] = households["household_vehicles"].mask(gq, 0)

    os.makedirs(args.out, exist_ok=True)
    households[["HHID", "MAZ", "income", "PERSONS", "HHT", "VEHICL", "workers"]].to_csv(
        os.path.join(args.out, "households.csv"), index=False
    )
    psrc_persons = pd.DataFrame(
        {
            "PERID": persons["PERID"],
            "household_id": persons["HHID"],
            "age": persons["age"],
            "PNUM": persons["person_number"],
            "sex": np.where(persons["gender"] == "m", 1, 2),
            "pemploy": persons["pemploy"],
            "pstudent": persons["pstudent"],
            "ptype": persons["ptype"],
        }
    )
    psrc_persons.to_csv(os.path.join(args.out, "persons.csv"), index=False)
    print(
        f"wrote {len(households):,} households and {len(persons):,} persons "
        f"in {households['MAZ'].nunique():,} MAZs of {households['TAZ'].nunique():,} TAZs "
        f"to {args.out}"
    )


if __name__ == "__main__":
    main()
