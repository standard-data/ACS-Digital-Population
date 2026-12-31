# ActivitySim examples

Scripts for running [ActivitySim](https://activitysim.github.io/) models on the ACS Digital Population.

| Path | What it does |
| :--- | :--- |
| [`mtc/`](mtc/) | Runs ActivitySim's MTC example models (San Francisco Bay Area) on the ACS Digital Population, start to finish. Start here. |
| [`make_crosswalk.py`](make_crosswalk.py) | Builds a block group → zone crosswalk for any model's zone system, from 2020 Census blocks. |

## Using another model

Every ActivitySim model reads a households table and a persons table, but each model names and codes its columns its own way. To adapt the MTC example to another model:

1. **Build a crosswalk to the model's zones.** Download the model's zone polygons and the [2020 Census block file](https://www2.census.gov/geo/tiger/TIGER2020/TABBLOCK20/) for each state the model covers, `tl_2020_<state FIPS>_tabblock20.zip`. Then run:

   ```
   python make_crosswalk.py --zones zones.shp --zone-field TAZ \
       --blocks tl_2020_06_tabblock20.zip --counties 06075 --out bg_zone.csv
   ```

   Each block goes to the zone that contains its internal point. A block group's share of a zone is the share of its 2020 population living there. `--counties` is optional; it limits the blocks to the counties the model covers.

2. **Copy `mtc/to_mtc.py` and change its output.** The reading, zone draw and income conversion carry over unchanged. Rename the output columns to the ones in your model's `settings.yaml` (`input_table_list`). Replace the person-type rules in `code_persons` with your model's. Change `--income-factor` if your model wants dollars of a year other than 2000.
