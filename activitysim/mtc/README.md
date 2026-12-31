# ActivitySim MTC example on the ACS Digital Population

This folder runs ActivitySim's San Francisco example model, `prototype_mtc_sf`, with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example is built on the Metropolitan Transportation Commission's (MTC) Travel Model One for the San Francisco Bay Area. It uses MTC's 1,454 travel analysis zones (TAZ); the San Francisco example covers the 190 zones in San Francisco.

| File | What it is |
| :--- | :--- |
| `to_mtc.py` | Converts the release's California files to the example's `households.csv` and `persons.csv`. |
| `bg_taz1454.csv` | Share of each Bay Area block group's population in each MTC zone, built by [`../make_crosswalk.py`](../make_crosswalk.py) from 2020 Census blocks and [MTC's zone boundaries](https://services3.arcgis.com/i2dkYWmb4wHvYPda/ArcGIS/rest/services/transportation_analysis_zones_1454/FeatureServer/0). |

Tested with ActivitySim 1.6.0 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas and NumPy, which `to_mtc.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim
   ```

2. **Create the San Francisco example.** This downloads the example's configuration, zones and skims into `prototype_mtc_sf/`.

   ```
   activitysim create -e prototype_mtc_sf -d .
   ```

3. **Download the California file**, `2024_06_california.zip`, from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave it zipped.

4. **Convert it.** With this folder's `to_mtc.py` and `bg_taz1454.csv` side by side:

   ```
   python to_mtc.py --zip 2024_06_california.zip \
       --land-use prototype_mtc_sf/data/land_use.csv \
       --out prototype_mtc_sf/data_acsdp
   ```

   It reads the nine Bay Area counties, keeps the households in the example's 190 zones, and writes `households.csv` and `persons.csv` to `prototype_mtc_sf/data_acsdp/`. It prints `wrote 390,242 households and 824,777 persons in 190 zones`.

5. **Run the model.**

   ```
   cd prototype_mtc_sf
   activitysim run -c configs -d data_acsdp -d data -o output_acsdp
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. The example's own population stays in `data/`; run `activitysim run -c configs -d data -o output` to compare against it.

   The example's settings simulate a random sample of 100,000 households. To run them all, set `households_sample_size: 0` in `configs/settings.yaml`.

### Other MTC examples

The same steps work for the 25-zone `prototype_mtc` and the whole-region `prototype_mtc_full`: create that example instead, and point `--land-use` at its `data/land_use.csv`. For `prototype_mtc_full` the converter writes every Bay Area household, about 3 million. We have run only the San Francisco example.

## Expected results

Each run of the steps above took about 13 minutes on a laptop: ActivitySim runs on one processor core with these settings. Your numbers should match these closely; a different `--seed` moves them slightly.

| Result, 100,000 sampled households | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Persons | 222,567 | 212,235 |
| Persons per household | 2.23 | 2.12 |
| Workers per household | 1.29 | 1.22 |
| Vehicles per household | 1.03 | 1.07 |
| Median household income, 2000 dollars | $45,000 | $69,133 |
| Tours per person | 1.28 | 1.33 |
| Trips per person | 3.15 | 3.28 |

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Transit | 25.7 | 24.5 |
| Shared ride | 23.6 | 24.4 |
| Drive alone | 20.6 | 22.0 |
| Walk | 18.6 | 17.9 |
| Taxi or ride-hailing | 7.1 | 7.1 |
| Bike | 4.4 | 4.2 |

## How the conversion works

**Zones.** Each household is placed in one MTC zone. Its block group's shares in `bg_taz1454.csv` are the chances of each zone, and a random draw keyed on the `household_id` picks one. The same inputs always give the same zones; `--seed` changes the draw.

**Households.**

| Example column | From |
| :--- | :--- |
| `HHID` | A number from 1, in `household_id` order |
| `TAZ` | The drawn zone |
| `income` | `household_income` in 2000 dollars: times 172.2 / 313.689, the U.S. CPI-U annual averages for 2000 and 2024. Pass `--income-factor` for another release year. |
| `PERSONS` | Number of persons |
| `HHT` | `pums_hht` |
| `VEHICL` | `household_vehicles` |
| `workers` | Persons with `pemploy` 1 or 2 |

Group-quarters residents become one-person households with `HHT` 0, `income` 0 and `VEHICL` 0.

**Persons.** `PERID` numbers persons from 1, by household and `person_number`. `PNUM` is `person_number`, and `sex` is 1 for `m` and 2 for `f`. The example's employment, student and person-type codes come from `age` and the PUMS codes:

Each code takes the value of the first rule that matches.

`pemploy`, employment status:

| Rule | Value |
| :--- | :--- |
| `age` under 16 | 4, under 16 |
| `pums_esr` 3 (unemployed) or 6 (not in labor force) | 3, not employed |
| `pums_wkhp` empty or 0, or `pums_wkhp` 35+ hours a week and `pums_wkwn` 31+ weeks | 1, full-time |
| everyone else | 2, part-time |

`pstudent`, student status:

| Rule | Value |
| :--- | :--- |
| `pemploy` 1 and `age` 16+ | 3, not a student |
| `pums_schg` 01–14 (preschool through grade 12) | 1, grade school, if `age` 19 or under; else 2, university |
| `pums_schg` 15–16 (college or graduate school) | 2, university, if `age` 16+; else 1, grade school |
| `age` under 16 | 1, grade school |
| everyone else | 3, not a student |

`ptype`, person type:

| Rule | Value |
| :--- | :--- |
| `pstudent` 1 and `pemploy` not 1 | 8, preschool, if `age` under 6; 6, driving-age student, if `age` 16+; else 7, school child |
| `pstudent` 2 and `pemploy` not 1 | 3, university student |
| `pemploy` 1 | 1, full-time worker |
| `pstudent` 3 and `pemploy` 2 | 2, part-time worker |
| `pstudent` 3 and `age` 65+ | 5, retired |
| `pstudent` 3 and `age` under 6 | 8, preschool |
| everyone else | 4, non-worker |

`pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html). To use different rules, edit `code_persons` in `to_mtc.py`.

## How it differs from the example's population

The example's synthetic population comes with Travel Model One. The ACS Digital Population represents 2020–2024, so some differences are real change, not errors:

* **Income is much higher.** About 40% of San Francisco households earn over $100,000 in 2000 dollars ($182,000 in 2024 dollars). That matches the ACS 2020–2024 income estimates for San Francisco. The example's population has 23% of households above that line.
* **Fewer households.** 390,242 households and group-quarters residents, against the example's 412,758.
* **No household has more than 7 people.** See [Known characteristics](../../README.md#known-characteristics).
