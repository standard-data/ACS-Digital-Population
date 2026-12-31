"""Convert the ACS Digital Population to ActivitySim prototype_mtc inputs.

Reads the county files of one or more state zips, keeps the counties in the
crosswalk, and writes households.csv and persons.csv in the columns the MTC
example reads (MTC Travel Model One names, renamed by the example's settings):

    households.csv  HHID, TAZ, income, PERSONS, HHT, VEHICL, workers
    persons.csv     PERID, household_id, age, PNUM, sex, pemploy, pstudent, ptype

Each household is placed in a TAZ drawn from its block group's crosswalk shares
(block_group_to_taz.csv), with a draw seeded by its household_id, so the same inputs
always give the same TAZs. Income moves from release dollars to 2000 dollars.
Group-quarters residents become one-person households with HHT 0, income 0 and
0 vehicles. pemploy, pstudent and ptype follow the rules in README.md.

With --land-use, only households in the zones of that land_use.csv are written:
use it for prototype_mtc_sf (190 zones) or prototype_mtc (25 zones).

Example:
    python to_mtc.py --zip 2024_06_california.zip \\
        --land-use prototype_mtc_sf/data/land_use.csv --out prototype_mtc_sf/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2000 = 172.2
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


def draw_taz(households: pd.DataFrame, xwalk: pd.DataFrame, seed: int) -> pd.Series:
    """A TAZ for each household, drawn from its block group's crosswalk shares."""
    key = f"{seed:016d}"[-16:]
    u = pd.util.hash_pandas_object(
        households["household_id"], index=False, hash_key=key
    ).to_numpy() / float(2**64)
    xw = xwalk.sort_values(["bg_geoid", "TAZ"]).copy()
    xw["hi"] = xw.groupby("bg_geoid")["share"].cumsum()
    xw["lo"] = xw["hi"] - xw["share"]
    xw.loc[~xw["bg_geoid"].duplicated(keep="last"), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(households)), "bg_geoid": households["bg_geoid"], "u": u}
    ).merge(xw[["bg_geoid", "TAZ", "lo", "hi"]], on="bg_geoid")
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    taz = pd.Series(pd.NA, index=households.index, dtype="Int64")
    taz.iloc[pairs["row"].to_numpy()] = pairs["TAZ"].to_numpy()
    missing = taz.isna()
    if missing.any():
        raise SystemExit(
            f"{int(missing.sum()):,} households in block groups missing from the crosswalk, "
            f"e.g. {households.loc[missing, 'bg_geoid'].iloc[0]}"
        )
    return taz


def code_persons(persons: pd.DataFrame) -> pd.DataFrame:
    """MTC pemploy, pstudent and ptype from age and the PUMS work and school codes."""
    age = persons["age"]
    esr = persons["pums_esr"]
    wkhp = persons["pums_wkhp"].fillna(0)
    wkwn = persons["pums_wkwn"].fillna(0)
    schg = pd.to_numeric(persons["pums_schg"], errors="coerce")

    pemploy = np.select(
        [age < 16, esr.isin(["3", "6"]), (wkhp == 0) | ((wkhp >= 35) & (wkwn >= 31))],
        [4, 3, 1],
        2,
    )
    k12 = schg.between(1, 14)
    univ = schg.isin([15, 16])
    pstudent = np.select(
        [
            (pemploy == 1) & (age >= 16),
            k12,
            univ,
            ~k12 & ~univ & (age < 16),
        ],
        [3, np.where(age <= 19, 1, 2), np.where(age >= 16, 2, 1), 1],
        3,
    )
    worker = pemploy == 1
    ptype = np.select(
        [
            (pstudent == 1) & ~worker & (age < 6),
            (pstudent == 1) & ~worker & (age >= 16),
            (pstudent == 1) & ~worker,
            (pstudent == 2) & ~worker,
            worker,
            (pstudent == 3) & (pemploy == 2),
            (pstudent == 3) & (age >= 65),
            (pstudent == 3) & (age < 6),
        ],
        [8, 6, 7, 3, 1, 2, 5, 8],
        4,
    )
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
        "--land-use", help="keep only households in the zones of this land_use.csv"
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2000 / CPI_2024,
        help="multiplier from release dollars to 2000 dollars "
        "(default: CPI-U annual average 2000 / 2024 = 172.2 / 313.689)",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the TAZ draw")
    parser.add_argument(
        "--out", required=True, help="folder for households.csv and persons.csv"
    )
    args = parser.parse_args()

    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    households, persons = read_release(args.zip, set(xwalk["bg_geoid"].str[:5]))
    households = households.sort_values("household_id", ignore_index=True)
    households["HHID"] = np.arange(1, len(households) + 1)
    households["TAZ"] = draw_taz(households, xwalk, args.seed)

    persons = code_persons(persons).merge(
        households[["household_id", "HHID", "TAZ"]], on="household_id", validate="m:1"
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
        (households["household_income"] * args.income_factor)
        .round()
        .astype("Int64")
        .mask(gq, 0)
    )
    households["HHT"] = (
        pd.to_numeric(households["pums_hht"]).fillna(0).astype(int).mask(gq, 0)
    )
    households["VEHICL"] = households["household_vehicles"].mask(gq, 0)

    if args.land_use:
        land_use = pd.read_csv(args.land_use)
        zone_col = "TAZ" if "TAZ" in land_use else "zone_id"
        zones = set(land_use[zone_col])
        households = households[households["TAZ"].isin(zones)]
        persons = persons[persons["TAZ"].isin(zones)]

    os.makedirs(args.out, exist_ok=True)
    households[["HHID", "TAZ", "income", "PERSONS", "HHT", "VEHICL", "workers"]].to_csv(
        os.path.join(args.out, "households.csv"), index=False
    )
    mtc_persons = pd.DataFrame(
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
    mtc_persons.to_csv(os.path.join(args.out, "persons.csv"), index=False)
    print(
        f"wrote {len(households):,} households and {len(persons):,} persons "
        f"in {households['TAZ'].nunique():,} zones to {args.out}"
    )


if __name__ == "__main__":
    main()
