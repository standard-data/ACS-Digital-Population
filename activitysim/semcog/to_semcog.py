"""Convert the ACS Digital Population to ActivitySim production_semcog inputs.

Reads the Michigan zip of a release, keeps the block groups that touch the zones
of the example's land_use.csv, and writes households.csv and persons.csv in the
columns the SEMCOG example reads (raw PUMS-style names, renamed by the example's
settings):

    households.csv  household_id, persons, age_of_head, race_id, cars, children,
                    type, hincp, adjinc, hht, maz, taz
    persons.csv     person_id, age, household_id, member_id, sex, relate, race_id,
                    esr, wkhp, wkw, schg, mil, naicsp, industry, maz_seqid, zone_id

The SEMCOG model is a two-zone model. Each household is placed in a TAZ drawn
from its block group's crosswalk shares (block_group_to_taz.csv), then in an MAZ
of that TAZ drawn from the land_use.csv shares: tot_hhs for households, grppop
for group quarters, tot_acres where a TAZ has none. Both draws are seeded by the
household_id, so the same inputs always give the same zones.

Income moves from release dollars to 2019 dollars. Institutional group-quarters
residents are left out: the SEMCOG population has only non-institutional group
quarters (type 3). The industry code (NAICSP), the relationship (RELSHIPP) and
the personal income of group-quarters residents (PINCP) are not in the release:
they come from the Census Bureau's Michigan PUMS person file of the release's
PUMS vintage, joined on pums_serialno and person_number.

Example:
    python to_semcog.py --zip 2024_26_michigan.zip --pums csv_pmi.zip \\
        --land-use production_semcog/data/land_use.csv \\
        --out production_semcog/data_acsdp
"""

import argparse
import os
import zipfile

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
CPI_2019 = 255.657
CPI_2024 = 313.689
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
    "race": str,
    "hispanic": str,
    "pums_esr": "Int64",
    "pums_wkhp": "Int64",
    "pums_wkwn": "Int64",
    "pums_schg": "Int64",
    "pums_mil": "Int64",
}
PUMS_COLUMNS = ["SERIALNO", "SPORDER", "NAICSP", "RELSHIPP", "PINCP", "ADJINC"]
# PUMS RELSHIPP (2019 on) -> the older RELP codes the SEMCOG population uses.
RELATE = {
    20: 0,
    21: 1,
    22: 13,
    23: 1,
    24: 13,
    25: 2,
    26: 3,
    27: 4,
    28: 5,
    29: 6,
    30: 7,
    31: 8,
    32: 9,
    33: 10,
    34: 12,
    35: 14,
    36: 15,
    37: 16,
    38: 17,
}
# First two NAICSP characters -> SEMCOG industry code, as in the example's persons.csv.
INDUSTRY = {
    "11": 1,
    "21": 1,
    "23": 2,
    "31": 3,
    "32": 3,
    "33": 3,
    "3M": 3,
    "42": 4,
    "44": 5,
    "45": 5,
    "4M": 5,
    "48": 6,
    "49": 6,
    "22": 7,
    "51": 8,
    "52": 9,
    "53": 9,
    "54": 10,
    "55": 11,
    "56": 12,
    "61": 13,
    "62": 14,
    "71": 16,
    "72": 16,
    "81": 17,
    "92": 18,
}


def read_release(zips: list, counties: set, bgs: set) -> tuple:
    """Households and persons of the block groups, from the release's state zips."""
    households, persons = [], []
    for path in zips:
        with zipfile.ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if name[:5] not in counties:
                    continue
                if name.endswith("_households.csv"):
                    df = pd.read_csv(
                        z.open(name),
                        usecols=list(HOUSEHOLD_COLUMNS),
                        dtype=HOUSEHOLD_COLUMNS,
                    )
                    households.append(df[df["bg_geoid"].isin(bgs)])
                elif name.endswith("_persons.csv"):
                    df = pd.read_csv(
                        z.open(name),
                        usecols=list(PERSON_COLUMNS),
                        dtype=PERSON_COLUMNS,
                    )
                    persons.append(df[df["household_id"].str[:12].isin(bgs)])
    if not households:
        raise SystemExit("no county files of the land use zones' counties in the zips")
    return pd.concat(households, ignore_index=True), pd.concat(
        persons, ignore_index=True
    )


def read_pums(path: str, serialnos: set) -> pd.DataFrame:
    """NAICSP, RELSHIPP and PINCP (in release dollars) of the PUMS person records."""
    with zipfile.ZipFile(path) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv"))
        pums = pd.read_csv(z.open(name), usecols=PUMS_COLUMNS, dtype=str)
    pums = pums[pums["SERIALNO"].isin(serialnos)]
    return pd.DataFrame(
        {
            "pums_serialno": pums["SERIALNO"],
            "person_number": pums["SPORDER"].astype(int),
            "naicsp": pums["NAICSP"].fillna("-9"),
            "relshipp": pums["RELSHIPP"].astype(int),
            "pincp": pd.to_numeric(pums["PINCP"]) * pd.to_numeric(pums["ADJINC"]) / 1e6,
        }
    )


def uniform(ids: pd.Series, seed: int, salt: str) -> np.ndarray:
    """A number in [0, 1) for each id, fixed by the id, the seed and the salt."""
    key = (salt + f"{seed:016d}")[-16:]
    return pd.util.hash_pandas_object(
        ids, index=False, hash_key=key
    ).to_numpy() / float(2**64)


def draw(
    u: np.ndarray, keys: pd.Series, table: pd.DataFrame, key: str, zone: str
) -> np.ndarray:
    """For each row, the zone whose cumulative share range in its key's rows holds u."""
    xw = table.sort_values([key, zone]).copy()
    xw["hi"] = xw.groupby(key)["share"].cumsum()
    xw["lo"] = xw["hi"] - xw["share"]
    xw.loc[~xw[key].duplicated(keep="last"), "hi"] = 2.0
    pairs = pd.DataFrame(
        {"row": np.arange(len(keys)), key: keys.to_numpy(), "u": u}
    ).merge(xw[[key, zone, "lo", "hi"]], on=key)
    pairs = pairs[(pairs["u"] >= pairs["lo"]) & (pairs["u"] < pairs["hi"])]
    out = pd.Series(pd.NA, index=range(len(keys)), dtype="Int64")
    out.iloc[pairs["row"].to_numpy()] = pairs[zone].to_numpy()
    if out.isna().any():
        raise SystemExit(
            f"{int(out.isna().sum()):,} rows with no {zone} to draw from, "
            f"e.g. {key} {keys.iloc[int(np.flatnonzero(out.isna())[0])]}"
        )
    return out.to_numpy(dtype=int)


def maz_shares(land_use: pd.DataFrame, weight: str) -> pd.DataFrame:
    """Share of each MAZ in its TAZ by a land_use column; tot_acres where a TAZ has none."""
    lu = land_use[["MAZ", "TAZ", weight, "tot_acres"]].copy()
    total = lu.groupby("TAZ")[weight].transform("sum")
    w = lu[weight].where(total > 0, lu["tot_acres"])
    lu["share"] = w / w.groupby(lu["TAZ"]).transform("sum")
    return lu[["TAZ", "MAZ", "share"]]


def code_persons(persons: pd.DataFrame) -> pd.DataFrame:
    """SEMCOG PUMS-style person codes from the release and PUMS fields."""
    wkwn = persons["pums_wkwn"].fillna(0)
    wkw = np.select(
        [wkwn >= 50, wkwn >= 48, wkwn >= 40, wkwn >= 27, wkwn >= 14, wkwn >= 1],
        [1, 2, 3, 4, 5, 6],
        -9,
    )
    race_id = np.select(
        [
            persons["hispanic"] == "true",
            persons["race"] == "white",
            persons["race"] == "black",
        ],
        [3, 1, 2],
        4,
    )
    hospital = persons["naicsp"].str[:3] == "622"
    industry = persons["naicsp"].str[:2].map(INDUSTRY).fillna(0).astype(int)
    industry = industry.mask(hospital, 15)
    return persons.assign(
        sex=np.where(persons["gender"] == "m", 1, 2),
        relate=persons["relshipp"].map(RELATE),
        race_id=race_id,
        esr=persons["pums_esr"].fillna(-9),
        wkhp=persons["pums_wkhp"].fillna(-9),
        wkw=wkw,
        schg=persons["pums_schg"].fillna(-9),
        mil=persons["pums_mil"].fillna(-9),
        industry=industry,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--zip", required=True, nargs="+", help="state zip(s) of a release"
    )
    parser.add_argument(
        "--pums",
        required=True,
        help="Census PUMS person file of the release's PUMS vintage (csv_pmi.zip)",
    )
    parser.add_argument(
        "--land-use",
        required=True,
        help="the example's land_use.csv: its zones, and the MAZ shares of each TAZ",
    )
    parser.add_argument(
        "--crosswalk",
        default=os.path.join(HERE, "block_group_to_taz.csv"),
        help="block group -> TAZ shares (default: block_group_to_taz.csv next to this script)",
    )
    parser.add_argument(
        "--income-factor",
        type=float,
        default=CPI_2019 / CPI_2024,
        help="multiplier from release dollars to 2019 dollars "
        "(default: CPI-U annual average 2019 / 2024 = 255.657 / 313.689)",
    )
    parser.add_argument("--seed", type=int, default=0, help="seed of the zone draws")
    parser.add_argument(
        "--out", required=True, help="folder for households.csv and persons.csv"
    )
    args = parser.parse_args()

    land_use = pd.read_csv(args.land_use)
    xwalk = pd.read_csv(args.crosswalk, dtype={"bg_geoid": str})
    bgs = set(xwalk.loc[xwalk["TAZ"].isin(land_use["TAZ"]), "bg_geoid"])
    xwalk = xwalk[xwalk["bg_geoid"].isin(bgs)]
    households, persons = read_release(args.zip, {b[:5] for b in bgs}, bgs)

    households = households[
        households["household_type"] != "institutional group quarters"
    ]
    households = households.sort_values("household_id", ignore_index=True)
    households["taz"] = draw(
        uniform(households["household_id"], args.seed, "taz"),
        households["bg_geoid"],
        xwalk,
        "bg_geoid",
        "TAZ",
    )
    households = households[households["taz"].isin(land_use["TAZ"])]
    households = households.reset_index(drop=True)
    gq = households["household_type"] != "household"
    maz = np.zeros(len(households), dtype=int)
    for is_gq, weight in [(False, "tot_hhs"), (True, "grppop")]:
        rows = (gq == is_gq).to_numpy()
        maz[rows] = draw(
            uniform(households.loc[rows, "household_id"], args.seed, "maz"),
            households.loc[rows, "taz"],
            maz_shares(land_use, weight),
            "TAZ",
            "MAZ",
        )
    households["maz"] = maz
    households["hh_num"] = np.arange(1, len(households) + 1)

    persons = persons.merge(
        households[["household_id", "hh_num", "pums_serialno", "maz", "taz"]],
        on="household_id",
        validate="m:1",
    )
    pums = read_pums(args.pums, set(persons["pums_serialno"]))
    persons = persons.merge(
        pums, on=["pums_serialno", "person_number"], how="left", validate="m:1"
    )
    if persons["relshipp"].isna().any():
        raise SystemExit(
            f"{int(persons['relshipp'].isna().sum()):,} persons not found in {args.pums}: "
            "use the PUMS person file of the release's pums_vintage"
        )
    persons = code_persons(persons)
    persons = persons.sort_values(["hh_num", "person_number"], ignore_index=True)
    persons["person_id"] = np.arange(1, len(persons) + 1)

    head = persons[persons["person_number"] == 1].set_index("hh_num")
    counts = (
        persons.assign(child=persons["age"] <= 17)
        .groupby("hh_num")
        .agg(persons=("person_id", "size"), children=("child", "sum"))
    )
    households = households.join(counts, on="hh_num")
    income = (
        households["household_income"]
        .astype(float)
        .where(~gq, households["hh_num"].map(head["pincp"]).fillna(0))
    )
    out_households = pd.DataFrame(
        {
            "household_id": households["hh_num"],
            "persons": households["persons"],
            "age_of_head": households["hh_num"].map(head["age"]),
            "race_id": households["hh_num"].map(head["race_id"]),
            "cars": households["household_vehicles"].mask(gq, -9),
            "children": households["children"].where(
                ~gq, np.where(households["children"] > 0, 1, -9)
            ),
            "type": np.where(gq, 3, 1),
            "hincp": (income * args.income_factor).round(),
            "adjinc": 1000000,
            "hht": pd.to_numeric(households["pums_hht"]).fillna(0).astype(int),
            "maz": households["maz"],
            "taz": households["taz"],
        }
    )
    out_persons = pd.DataFrame(
        {
            "person_id": persons["person_id"],
            "age": persons["age"],
            "household_id": persons["hh_num"],
            "member_id": persons["person_number"],
            "sex": persons["sex"],
            "relate": persons["relate"],
            "race_id": persons["race_id"],
            "esr": persons["esr"].astype(float),
            "wkhp": persons["wkhp"].astype(float),
            "wkw": persons["wkw"].astype(float),
            "schg": persons["schg"].astype(float),
            "mil": persons["mil"].astype(float),
            "naicsp": persons["naicsp"],
            "industry": persons["industry"],
            "maz_seqid": persons["maz"],
            "zone_id": persons["taz"],
        }
    )

    os.makedirs(args.out, exist_ok=True)
    out_households.to_csv(os.path.join(args.out, "households.csv"), index=False)
    out_persons.to_csv(os.path.join(args.out, "persons.csv"), index=False)
    print(
        f"wrote {len(out_households):,} households and {len(out_persons):,} persons "
        f"in {out_households['maz'].nunique():,} MAZs of "
        f"{out_households['taz'].nunique():,} TAZs to {args.out}"
    )


if __name__ == "__main__":
    main()
