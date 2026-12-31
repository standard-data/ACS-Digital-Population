"""Convert the ACS Digital Population to ActivitySim prototype_mwcog inputs.

Reads the county files of the release's state zips (District of Columbia, Maryland,
Virginia and West Virginia for the MWCOG region), keeps the counties in the crosswalk,
and writes the two population files the MWCOG example reads, in its PUMS-style columns:

    combined_synthetic_hh_2018.csv   household_id, TAZ, TYPE, NP, VEH, HHT, hhincadj,
                                     workers, has_children
    combined_synthetic_per_2018.csv  person_id, household_id, TAZ, per_num, AGEP, SEX,
                                     WKHP, WKW, ESR, SCHG, MIL

Each household is placed in a TAZ drawn from its block group's crosswalk shares
(block_group_to_taz.csv), with a draw seeded by its household_id, so the same inputs
always give the same TAZs. Block groups outside the model region are not in the
crosswalk, and a block group partly outside it has shares that sum to less than 1;
households in those block groups, or whose draw falls in the outside part, are left out.
Income moves from release dollars to 2018 dollars. Institutional group-quarters
residents are left out; non-institutional ones become one-person households of TYPE 3.
The example derives its own employment, student and person types from ESR, WKHP, WKW
and SCHG; this script only recodes those fields to the example's conventions (see
README.md).

With --land-use, only households in the zones of that land_use file are written:
use it for prototype_mwcog (53 zones).

Example:
    python to_mwcog.py --zip 2024_11_district_of_columbia.zip 2024_24_maryland.zip \\
        2024_51_virginia.zip 2024_54_west_virginia.zip \\
        --land-use prototype_mwcog/data/LU_taz3722_rnd91a_2018_adj_enrollment.csv --out prototype_mwcog/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2018 = 251.107
CPI_2024 = 313.689
NA = -9
HOUSEHOLD_COLUMNS = {
    "household_id": str,
    "bg_geoid": str,
    "household_type": str,
    "household_income": "Int64",
    "household_vehicles": "Int64",
    "household_children": "boolean",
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
    "pums_mil": str,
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
    found = {h["bg_geoid"].iloc[0][:5] for h in households}
    if counties - found:
        raise SystemExit(
            f"counties missing from the zips: {', '.join(sorted(counties - found))}"
        )
    return pd.concat(households, ignore_index=True), pd.concat(
        persons, ignore_index=True
    )


def draw_taz(households: pd.DataFrame, xwalk: pd.DataFrame, seed: int) -> pd.Series:
    """A TAZ for each household, drawn from its block group's crosswalk shares.

    Households in block groups outside the model region (not in the crosswalk), or
    whose draw falls past the shares of a block group partly outside it, get no TAZ (NA).
    """
    key = f"{seed:016d}"[-16:]
    u = pd.util.hash_pandas_object(
        households["household_id"], index=False, hash_key=key
    ).to_numpy() / float(2**64)
    xw = xwalk.sort_values(["bg_geoid", "TAZ"]).copy()
    xw["hi"] = xw.groupby("bg_geoid")["share"].cumsum()
    xw["lo"] = xw["hi"] - xw["share"]
    last = ~xw["bg_geoid"].duplicated(keep="last")
    xw.loc[last & (xw["hi"] > 0.9999), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(households)), "bg_geoid": households["bg_geoid"], "u": u}
    ).merge(xw[["bg_geoid", "TAZ", "lo", "hi"]], on="bg_geoid")
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    taz = pd.Series(pd.NA, index=households.index, dtype="Int64")
    taz.iloc[pairs["row"].to_numpy()] = pairs["TAZ"].to_numpy()
    return taz


def weeks_code(wkwn: pd.Series) -> np.ndarray:
    """PUMS WKW (weeks worked, 2018 and earlier coding) from PUMS WKWN (number of weeks)."""
    w = wkwn.fillna(0).to_numpy()
    return np.select(
        [w >= 50, w >= 48, w >= 40, w >= 27, w >= 14, w >= 1],
        [1, 2, 3, 4, 5, 6],
        NA,
    )


def code(values: pd.Series) -> np.ndarray:
    """A PUMS code as an integer, -9 when empty, as in the example's files."""
    return pd.to_numeric(values, errors="coerce").fillna(NA).astype(int).to_numpy()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--zip",
        required=True,
        nargs="+",
        action="extend",
        help="state zip(s) of a release; repeat or list several",
    )
    parser.add_argument(
        "--crosswalk",
        default=os.path.join(HERE, "block_group_to_taz.csv"),
        help="block group -> TAZ shares (default: block_group_to_taz.csv next to this script)",
    )
    parser.add_argument(
        "--land-use", help="keep only households in the zones of this land_use file"
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2018 / CPI_2024,
        help="multiplier from release dollars to 2018 dollars "
        "(default: CPI-U annual average 2018 / 2024 = 251.107 / 313.689)",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the TAZ draw")
    parser.add_argument(
        "--out", required=True, help="folder for the households and persons files"
    )
    args = parser.parse_args()

    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    households, persons = read_release(args.zip, set(xwalk["bg_geoid"].str[:5]))
    households = households[
        households["household_type"] != "institutional group quarters"
    ]
    households = households.sort_values("household_id", ignore_index=True)
    households["TAZ"] = draw_taz(households, xwalk, args.seed)
    outside = int(households["TAZ"].isna().sum())
    households = households[households["TAZ"].notna()].reset_index(drop=True)
    households["hh_num"] = np.arange(1, len(households) + 1)

    persons = persons.merge(
        households[["household_id", "hh_num", "TAZ"]], on="household_id", validate="m:1"
    )
    persons = persons.sort_values(["hh_num", "person_number"], ignore_index=True)
    persons["ESR"] = code(persons["pums_esr"])

    gq = (households["household_type"] != "household").to_numpy()
    counts = (
        persons.assign(worker=persons["ESR"].isin([1, 2, 4, 5]))
        .groupby("hh_num")
        .agg(
            NP=("person_number", "size"),
            workers=("worker", "sum"),
            gender=("gender", "first"),
        )
    )
    households = households.join(counts, on="hh_num")
    income = (households["household_income"] * args.income_factor).round()

    if args.land_use:
        land_use = pd.read_csv(args.land_use)
        zone_col = "TAZ" if "TAZ" in land_use else "zone_id"
        zones = set(land_use[zone_col])
        keep = households["TAZ"].isin(zones).to_numpy()
        households, income, gq = households[keep], income[keep], gq[keep]
        persons = persons[persons["TAZ"].isin(zones)]

    os.makedirs(args.out, exist_ok=True)
    pd.DataFrame(
        {
            "household_id": households["hh_num"],
            "TAZ": households["TAZ"],
            "TYPE": np.where(gq, 3, 1),
            "NP": households["NP"],
            "VEH": np.where(gq, NA, households["household_vehicles"].fillna(NA)),
            "HHT": np.where(
                gq,
                np.where(households["gender"] == "m", 4, 6),
                code(households["pums_hht"]),
            ),
            "hhincadj": np.where(gq, 0, income.fillna(0)).astype(int),
            "workers": households["workers"],
            "has_children": np.where(
                gq, NA, households["household_children"].fillna(False).astype(int)
            ),
        }
    ).to_csv(os.path.join(args.out, "combined_synthetic_hh_2018.csv"), index=False)
    pd.DataFrame(
        {
            "person_id": np.arange(1, len(persons) + 1),
            "household_id": persons["hh_num"],
            "TAZ": persons["TAZ"],
            "per_num": persons["person_number"],
            "AGEP": persons["age"],
            "SEX": np.where(persons["gender"] == "m", 1, 2),
            "WKHP": persons["pums_wkhp"].fillna(NA).astype(int),
            "WKW": weeks_code(persons["pums_wkwn"]),
            "ESR": persons["ESR"],
            "SCHG": code(persons["pums_schg"]),
            "MIL": code(persons["pums_mil"]),
        }
    ).to_csv(os.path.join(args.out, "combined_synthetic_per_2018.csv"), index=False)
    print(
        f"wrote {len(households):,} households and {len(persons):,} persons "
        f"in {households['TAZ'].nunique():,} zones to {args.out} "
        f"({outside:,} households outside the model region left out)"
    )


if __name__ == "__main__":
    main()
