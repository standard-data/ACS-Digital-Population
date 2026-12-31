"""Build a block group -> model zone crosswalk from 2020 Census blocks.

Each 2020 Census block is placed in the zone that contains its internal point
(blocks whose point falls outside every zone go to the nearest zone). A block
group's share of a zone is the 2020 population of its blocks in that zone over
the block group's 2020 population; block groups with no population use housing
units instead. Block groups with neither are left out: they have no residents.

Inputs:
    --zones       any vector file GeoPandas can read (shapefile, GeoPackage,
                  GeoJSON, zipped shapefile) with one polygon per zone
    --zone-field  the zone id column in that file
    --blocks      one or more Census TIGER/Line 2020 block files, one per state:
                  https://www2.census.gov/geo/tiger/TIGER2020/TABBLOCK20/tl_2020_<state FIPS>_tabblock20.zip
    --counties    optional five-digit county FIPS codes to keep (faster when
                  the zones cover only part of a state)
    --out         output CSV

Output columns: bg_geoid (12-digit 2020 block group), zone, pop, hu, share.
The shares of each block group sum to 1.

Example:
    python make_crosswalk.py --zones taz.shp --zone-field TAZ \\
        --blocks tl_2020_06_tabblock20.zip --counties 06075 --out bg_taz.csv
"""

import argparse

import geopandas as gpd
import pandas as pd


def read_blocks(paths: list, counties: set) -> pd.DataFrame:
    """Block id, 2020 population, housing units and internal point of every block."""
    columns = ["GEOID20", "POP20", "HOUSING20", "INTPTLAT20", "INTPTLON20"]
    frames = []
    for path in paths:
        df = gpd.read_file(path, columns=columns, ignore_geometry=True)
        if counties:
            df = df[df["GEOID20"].str[:5].isin(counties)]
        frames.append(df)
    blocks = pd.concat(frames, ignore_index=True)
    return pd.DataFrame(
        {
            "block": blocks["GEOID20"],
            "pop": blocks["POP20"].astype(int),
            "hu": blocks["HOUSING20"].astype(int),
            "lat": blocks["INTPTLAT20"].astype(float),
            "lon": blocks["INTPTLON20"].astype(float),
        }
    )


def place_blocks(blocks: pd.DataFrame, zones: gpd.GeoDataFrame) -> pd.Series:
    """The zone of each block: the zone containing its internal point, else the nearest."""
    crs = zones.crs if zones.crs.is_projected else zones.estimate_utm_crs()
    zones = zones.to_crs(crs)
    points = gpd.GeoDataFrame(
        blocks[[]],
        geometry=gpd.points_from_xy(blocks["lon"], blocks["lat"]),
        crs=4326,
    ).to_crs(crs)
    inside = gpd.sjoin(points, zones, how="left", predicate="within")
    inside = inside[~inside.index.duplicated()]["zone"]
    outside = inside.isna()
    if outside.any():
        nearest = gpd.sjoin_nearest(points[outside], zones, how="left")
        inside[outside] = nearest[~nearest.index.duplicated()]["zone"]
    inside = inside.astype(zones["zone"].dtype)
    print(
        f"{len(blocks):,} blocks; {int(outside.sum()):,} outside every zone "
        f"({int(blocks.loc[outside, 'pop'].sum()):,} people) placed in the nearest zone"
    )
    return inside


def crosswalk(blocks: pd.DataFrame, zone: pd.Series) -> pd.DataFrame:
    """Block group -> zone rows with population, housing units and share."""
    df = blocks.assign(bg_geoid=blocks["block"].str[:12], zone=zone)
    out = df.groupby(["bg_geoid", "zone"], as_index=False)[["pop", "hu"]].sum()
    total = out.groupby("bg_geoid")[["pop", "hu"]].transform("sum")
    out["share"] = (out["pop"] / total["pop"]).where(
        total["pop"] > 0, out["hu"] / total["hu"].where(total["hu"] > 0)
    )
    empty = out["share"].isna()
    print(
        f"{out['bg_geoid'].nunique():,} block groups in {out['zone'].nunique():,} zones; "
        f"{int((out[~empty].groupby('bg_geoid').size() > 1).sum()):,} split across zones; "
        f"{out.loc[empty, 'bg_geoid'].nunique():,} with no population or housing left out"
    )
    return out[~empty]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--zones", required=True)
    parser.add_argument("--zone-field", required=True)
    parser.add_argument("--blocks", required=True, nargs="+")
    parser.add_argument("--counties", nargs="*", default=[])
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    zones = gpd.read_file(args.zones)[[args.zone_field, "geometry"]]
    zones = zones.rename(columns={args.zone_field: "zone"})
    blocks = read_blocks(args.blocks, set(args.counties))
    out = crosswalk(blocks, place_blocks(blocks, zones))
    out.to_csv(args.out, index=False)
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
