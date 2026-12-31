"""Convert the ACS Digital Population to ActivitySim sandag-abm3-example inputs.

Reads the San Diego County files of the California zip, adds three PUMS fields the
release does not carry (BLD, NAICSP, SOCP) by joining pums_serialno and
person_number to the 2020-2024 ACS PUMS for California, and writes households.csv
and persons.csv in the columns the SANDAG ABM3 example reads (SANDAG names,
renamed by the example's settings):

    households.csv  hhid, mgra, hinc, hworkers, veh, persons, hht, bldgsz,
                    unittype, poverty
    persons.csv     hhid, perid, pnum, age, sex, pemploy, pstudent, ptype, educ,
                    naics2_original_code, soc2

Each household is placed in an MGRA (the example's MAZ) drawn from its block
group's crosswalk shares (block_group_to_maz.csv), with a draw seeded by its
household_id, so the same inputs always give the same MGRAs. Income moves from
release dollars to 2022 dollars. Group-quarters residents become one-person
households with unittype 1, hht 0, bldgsz 0, income 0 and 0 vehicles.
The person codes follow the rules in README.md.

With --land-use, only households in the MGRAs of that land_use.csv are written:
use it for the example's test data (862 MGRAs and 12 external stations).

Example:
    python to_sandag.py --zip 2024_06_california.zip \\
        --pums-households csv_hca.zip --pums-persons csv_pca.zip \\
        --land-use sandag-abm3-example/data/land_use.csv \\
        --out sandag-abm3-example/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2022 = 292.655
CPI_2024 = 313.689
POVERTY_2020_FIRST = 12760
POVERTY_2020_EACH_MORE = 4480
HOUSEHOLD_COLUMNS = {
    "household_id": str,
    "bg_geoid": str,
    "household_type": str,
    "household_income": "Int64",
    "household_vehicles": "Int64",
    "pums_hht": str,
    "pums_serialno": str,
}
PERSON_COLUMNS = {
    "household_id": str,
    "person_number": int,
    "age": int,
    "gender": str,
    "educational_attainment": str,
    "pums_esr": str,
    "pums_wkhp": "Int64",
    "pums_schg": str,
}
EDUC = {
    "No diploma": 1,
    "High school diploma": 9,
    "Associate's degree": 9,
    "Bachelor's degree": 13,
    "Graduate/Professional degree": 13,
    "Doctorate degree": 13,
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


def read_pums(path: str, columns: list, serialnos: set) -> pd.DataFrame:
    """Columns of the PUMS records with these serial numbers, from a PUMS csv zip."""
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.startswith("psam_"))
        df = pd.read_csv(z.open(name), usecols=columns, engine="pyarrow")
    return df[df["SERIALNO"].isin(serialnos)]


def draw_zone(households: pd.DataFrame, xwalk: pd.DataFrame, seed: int) -> pd.Series:
    """An MGRA for each household, drawn from its block group's crosswalk shares."""
    key = f"{seed:016d}"[-16:]
    u = pd.util.hash_pandas_object(
        households["household_id"], index=False, hash_key=key
    ).to_numpy() / float(2**64)
    xw = xwalk.sort_values(["bg_geoid", "MAZ"]).copy()
    xw["hi"] = xw.groupby("bg_geoid")["share"].cumsum()
    xw["lo"] = xw["hi"] - xw["share"]
    xw.loc[~xw["bg_geoid"].duplicated(keep="last"), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(households)), "bg_geoid": households["bg_geoid"], "u": u}
    ).merge(xw[["bg_geoid", "MAZ", "lo", "hi"]], on="bg_geoid")
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    zone = pd.Series(pd.NA, index=households.index, dtype="Int64")
    zone.iloc[pairs["row"].to_numpy()] = pairs["MAZ"].to_numpy()
    missing = zone.isna()
    if missing.any():
        raise SystemExit(
            f"{int(missing.sum()):,} households in block groups missing from the crosswalk, "
            f"e.g. {households.loc[missing, 'bg_geoid'].iloc[0]}"
        )
    return zone


def naics2(naicsp: pd.Series) -> pd.Series:
    """SANDAG naics2_original_code from PUMS NAICSP."""
    code = naicsp.fillna("").astype(str)
    return pd.Series(
        np.select(
            [
                code == "",
                code == "999920",
                code.str.startswith("92811P"),
                code.str[:2].isin(["3M", "4M"]),
                code.str[:3].isin(["721", "722"]),
            ],
            ["0", "99", "MIL", code.str[:2], code.str[:3]],
            code.str[:2],
        ),
        index=naicsp.index,
    )


def code_persons(persons: pd.DataFrame) -> pd.DataFrame:
    """SANDAG pemploy, pstudent and ptype from age and the PUMS work and school codes."""
    age = persons["age"]
    esr = persons["pums_esr"]
    wkhp = persons["pums_wkhp"].fillna(0)
    schg = pd.to_numeric(persons["pums_schg"], errors="coerce")

    pemploy = np.select(
        [age < 16, esr.isin(["3", "6"]), wkhp >= 35],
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
    educ = persons["educational_attainment"].map(EDUC).fillna(1).astype(int)
    educ = educ.mask(age < 18, 0)
    return persons.assign(pemploy=pemploy, pstudent=pstudent, ptype=ptype, educ=educ)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--zip", required=True, nargs="+", help="state zip(s) of a release"
    )
    parser.add_argument(
        "--pums-households",
        required=True,
        help="ACS 5-year PUMS household file zip of the release's PUMS vintage (csv_hca.zip)",
    )
    parser.add_argument(
        "--pums-persons",
        required=True,
        help="ACS 5-year PUMS person file zip of the release's PUMS vintage (csv_pca.zip)",
    )
    parser.add_argument(
        "--crosswalk",
        default=os.path.join(HERE, "block_group_to_maz.csv"),
        help="block group -> MGRA shares (default: block_group_to_maz.csv next to this script)",
    )
    parser.add_argument(
        "--land-use", help="keep only households in the MGRAs of this land_use.csv"
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2022 / CPI_2024,
        help="multiplier from release dollars to 2022 dollars "
        "(default: CPI-U annual average 2022 / 2024 = 292.655 / 313.689)",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the MGRA draw")
    parser.add_argument(
        "--out", required=True, help="folder for households.csv and persons.csv"
    )
    args = parser.parse_args()

    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    households, persons = read_release(args.zip, set(xwalk["bg_geoid"].str[:5]))
    households = households.sort_values("household_id", ignore_index=True)
    households["hhid"] = np.arange(1, len(households) + 1)
    households["mgra"] = draw_zone(households, xwalk, args.seed)

    serialnos = set(households["pums_serialno"])
    bld = read_pums(args.pums_households, ["SERIALNO", "BLD"], serialnos)
    households = households.merge(
        bld, left_on="pums_serialno", right_on="SERIALNO", how="left", validate="m:1"
    )
    persons = persons.merge(
        households[["household_id", "hhid", "mgra", "pums_serialno"]],
        on="household_id",
        validate="m:1",
    )
    jobs = read_pums(
        args.pums_persons, ["SERIALNO", "SPORDER", "NAICSP", "SOCP"], serialnos
    )
    persons = persons.merge(
        jobs,
        left_on=["pums_serialno", "person_number"],
        right_on=["SERIALNO", "SPORDER"],
        how="left",
        validate="m:1",
    )
    persons = code_persons(persons)
    persons = persons.sort_values(["hhid", "person_number"], ignore_index=True)
    persons["perid"] = np.arange(1, len(persons) + 1)

    gq = households["household_type"] != "household"
    counts = (
        persons.assign(worker=persons["pemploy"].isin([1, 2]))
        .groupby("hhid")
        .agg(persons=("perid", "size"), hworkers=("worker", "sum"))
    )
    households = households.join(counts, on="hhid")
    households["hinc"] = (
        (households["household_income"].clip(lower=0) * args.income_factor)
        .round()
        .astype("Int64")
        .mask(gq, 0)
    )
    households["veh"] = households["household_vehicles"].mask(gq, 0)
    households["hht"] = (
        pd.to_numeric(households["pums_hht"]).fillna(0).astype(int).mask(gq, 0)
    )
    households["bldgsz"] = households["BLD"].fillna(0).astype(int).mask(gq, 0)
    households["unittype"] = gq.astype(int)
    households["poverty"] = households["hinc"] / (
        POVERTY_2020_FIRST + POVERTY_2020_EACH_MORE * (households["persons"] - 1)
    )

    if args.land_use:
        land_use = pd.read_csv(args.land_use, usecols=["MAZ"])
        zones = set(land_use["MAZ"])
        households = households[households["mgra"].isin(zones)]
        persons = persons[persons["mgra"].isin(zones)]

    os.makedirs(args.out, exist_ok=True)
    households[
        [
            "hhid",
            "mgra",
            "hinc",
            "hworkers",
            "veh",
            "persons",
            "hht",
            "bldgsz",
            "unittype",
            "poverty",
        ]
    ].to_csv(os.path.join(args.out, "households.csv"), index=False)
    sandag_persons = pd.DataFrame(
        {
            "hhid": persons["hhid"],
            "perid": persons["perid"],
            "pnum": persons["person_number"],
            "age": persons["age"],
            "sex": np.where(persons["gender"] == "m", 1, 2),
            "pemploy": persons["pemploy"],
            "pstudent": persons["pstudent"],
            "ptype": persons["ptype"],
            "educ": persons["educ"],
            "naics2_original_code": naics2(persons["NAICSP"]),
            "soc2": pd.to_numeric(persons["SOCP"].astype("string").str[:2])
            .fillna(0)
            .astype(int),
        }
    )
    sandag_persons.to_csv(os.path.join(args.out, "persons.csv"), index=False)
    print(
        f"wrote {len(households):,} households and {len(persons):,} persons "
        f"in {households['mgra'].nunique():,} zones to {args.out}"
    )


if __name__ == "__main__":
    main()
