"""Convert the ACS Digital Population to ActivitySim prototype_arc inputs.

Reads the county files of the Georgia zip, keeps the counties in the crosswalk,
and writes households.csv and persons.csv in the columns the ARC examples read
(PUMS-style names, renamed by the examples' settings):

    households.csv  household_id, maz, np, nwrkrs_esr, hincp, hht
    persons.csv     person_id, household_id, maz, sporder, agep, sex, esr,
                    wkw, wkhp, schg, pecasOcc

Each household is placed in an ARC zone drawn from its block group's crosswalk
shares (block_group_to_taz.csv), with a draw seeded by its household_id, so the
same inputs always give the same zones. The examples have one zone system: the
`maz` column holds the ARC model zone (MTAZ10). Income moves from release dollars
to 2011 dollars, the dollars of the examples' hincp. Group-quarters residents are
left out, as in the examples' own population, unless --group-quarters is given.
wkw, schg and pecasOcc follow the rules in README.md.

With --land-use, only households in the zones of that land_use.csv are written:
use it for prototype_arc_fulton (1,296 zones) or prototype_arc (36 zones).

Example:
    python to_arc.py --zip 2024_13_georgia.zip \\
        --land-use prototype_arc_fulton/data/land_use.csv \\
        --out prototype_arc_fulton/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2011 = 224.939
CPI_2024 = 313.689
MISSING = -9
OCCUPATION_BREAKS = [2600, 3000, 3700, 4000, 4200, 4700, 5000, 6000]
PECAS_OCC = [1, 2, 3, 2, 4, 2, 4, 1, 5]
HOUSEHOLD_COLUMNS = {
    "household_id": str,
    "bg_geoid": str,
    "household_type": str,
    "household_income": "Int64",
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
    "pums_occp": str,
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


def draw_zone(households: pd.DataFrame, xwalk: pd.DataFrame, seed: int) -> pd.Series:
    """A zone for each household, drawn from its block group's crosswalk shares."""
    key = f"{seed:016d}"[-16:]
    u = pd.util.hash_pandas_object(
        households["household_id"], index=False, hash_key=key
    ).to_numpy() / float(2**64)
    xw = xwalk.sort_values(["bg_geoid", "zone_id"]).copy()
    xw["hi"] = xw.groupby("bg_geoid")["share"].cumsum()
    xw["lo"] = xw["hi"] - xw["share"]
    xw.loc[~xw["bg_geoid"].duplicated(keep="last"), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(households)), "bg_geoid": households["bg_geoid"], "u": u}
    ).merge(xw[["bg_geoid", "zone_id", "lo", "hi"]], on="bg_geoid")
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    zone = pd.Series(pd.NA, index=households.index, dtype="Int64")
    zone.iloc[pairs["row"].to_numpy()] = pairs["zone_id"].to_numpy()
    missing = zone.isna()
    if missing.any():
        raise SystemExit(
            f"{int(missing.sum()):,} households in block groups missing from the crosswalk, "
            f"e.g. {households.loc[missing, 'bg_geoid'].iloc[0]}"
        )
    return zone


def code_persons(persons: pd.DataFrame) -> pd.DataFrame:
    """ARC esr, wkw, wkhp, schg and pecasOcc from the PUMS work and school codes."""
    esr = pd.to_numeric(persons["pums_esr"]).fillna(MISSING).astype(int)
    wkwn = persons["pums_wkwn"].fillna(0)
    wkw = np.select(
        [wkwn >= 50, wkwn >= 48, wkwn >= 40, wkwn >= 27, wkwn >= 14, wkwn >= 1],
        [1, 2, 3, 4, 5, 6],
        MISSING,
    )
    wkhp = persons["pums_wkhp"].fillna(MISSING).astype(int)
    schg = pd.to_numeric(persons["pums_schg"])
    schg = np.select(
        [schg <= 2, schg <= 6, schg <= 10, schg <= 14, schg <= 16],
        [schg, 3, 4, 5, schg - 9],
        MISSING,
    ).astype(int)
    occp = pd.to_numeric(persons["pums_occp"]).fillna(0)
    employed = esr.isin([1, 2, 4, 5])
    occupation = np.array(PECAS_OCC)[np.digitize(occp, OCCUPATION_BREAKS)]
    if (employed & (occp <= 0)).any():
        raise SystemExit("employed persons without an occupation code")
    pecas_occ = np.where(employed, occupation, 0)
    return persons.assign(
        esr=esr, wkw=wkw, wkhp=wkhp, schg=schg, pecasOcc=pecas_occ, worker=employed
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--zip", required=True, nargs="+", help="state zip(s) of a release"
    )
    parser.add_argument(
        "--crosswalk",
        default=os.path.join(HERE, "block_group_to_taz.csv"),
        help="block group -> zone shares (default: block_group_to_taz.csv next to this script)",
    )
    parser.add_argument(
        "--land-use", help="keep only households in the zones of this land_use.csv"
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2011 / CPI_2024,
        help="multiplier from release dollars to 2011 dollars "
        "(default: CPI-U annual average 2011 / 2024 = 224.939 / 313.689)",
    )
    parser.add_argument(
        "--group-quarters",
        action="store_true",
        help="also write group-quarters residents, as one-person households",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the zone draw")
    parser.add_argument(
        "--out", required=True, help="folder for households.csv and persons.csv"
    )
    args = parser.parse_args()

    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    households, persons = read_release(args.zip, set(xwalk["bg_geoid"].str[:5]))
    gq = households["household_type"] != "household"
    if not args.group_quarters:
        households = households[~gq]
        persons = persons[persons["household_id"].isin(households["household_id"])]
    households = households.sort_values("household_id", ignore_index=True)
    households["hh"] = np.arange(1, len(households) + 1)
    households["maz"] = draw_zone(households, xwalk, args.seed)

    persons = code_persons(persons).merge(
        households[["household_id", "hh", "maz"]], on="household_id", validate="m:1"
    )
    persons = persons.sort_values(["hh", "person_number"], ignore_index=True)
    persons["person_id"] = np.arange(1, len(persons) + 1)
    persons["sex"] = np.where(persons["gender"] == "m", 1, 2)

    counts = persons.groupby("hh").agg(
        np=("person_id", "size"), nwrkrs_esr=("worker", "sum")
    )
    households = households.join(counts, on="hh")
    gq = households["household_type"] != "household"
    households["hincp"] = (
        (households["household_income"] * args.income_factor)
        .round()
        .astype("Int64")
        .mask(gq, 0)
    )
    alone = persons.drop_duplicates("hh").set_index("hh")["sex"].map({1: 4, 2: 6})
    households["hht"] = (
        pd.to_numeric(households["pums_hht"])
        .astype("Int64")
        .fillna(households["hh"].map(alone))
    )

    if args.land_use:
        land_use = pd.read_csv(args.land_use)
        zones = set(land_use["zone_id"])
        households = households[households["maz"].isin(zones)]
        persons = persons[persons["maz"].isin(zones)]

    os.makedirs(args.out, exist_ok=True)
    arc_households = pd.DataFrame(
        {
            "household_id": households["hh"],
            "maz": households["maz"],
            "np": households["np"],
            "nwrkrs_esr": households["nwrkrs_esr"],
            "hincp": households["hincp"],
            "hht": households["hht"],
        }
    )
    arc_households.to_csv(os.path.join(args.out, "households.csv"), index=False)
    arc_persons = pd.DataFrame(
        {
            "person_id": persons["person_id"],
            "household_id": persons["hh"],
            "maz": persons["maz"],
            "sporder": persons["person_number"],
            "agep": persons["age"],
            "sex": persons["sex"],
            "esr": persons["esr"],
            "wkw": persons["wkw"],
            "wkhp": persons["wkhp"],
            "schg": persons["schg"],
            "pecasOcc": persons["pecasOcc"],
        }
    )
    arc_persons.to_csv(os.path.join(args.out, "persons.csv"), index=False)
    print(
        f"wrote {len(households):,} households and {len(persons):,} persons "
        f"in {households['maz'].nunique():,} zones to {args.out}"
    )


if __name__ == "__main__":
    main()
