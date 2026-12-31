<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# ActivitySim SANDAG example on the ACS Digital Population

This folder runs ActivitySim's [`sandag-abm3-example`](https://github.com/ActivitySim/sandag-abm3-example) with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example is built on the San Diego Association of Governments' (SANDAG) ABM3 model for San Diego County. ABM3 is a two-zone model. Households live in Master Geographic Reference Areas (MGRA, the example's `MAZ`), which nest in transportation analysis zones (TAZ). The full model uses SANDAG's Series 15 zones: 24,321 MGRAs. The example's test data covers 862 of them, in 373 TAZs in downtown San Diego and the neighborhoods around it, plus 12 external stations.

| File | What it is |
| :--- | :--- |
| `to_sandag.py` | Converts the release's San Diego County files to the example's `households.csv` and `persons.csv`. |
| `block_group_to_maz.csv` | Share of each San Diego County block group's 2020 population in each [Series 15 MGRA](https://services1.arcgis.com/HG80xaIVT1z1OdO5/ArcGIS/rest/services/Estimates_Senior_Minority_2025_MGRA/FeatureServer/0). See [Zones](#how-the-conversion-works). |
| `np_nan_fix/` | A two-line ActivitySim extension that restores `numpy.NaN`, which ActivitySim 1.6.0 uses and NumPy 2 removed. See step 6. |

Tested with ActivitySim 1.6.0, NumPy 2.4 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas, NumPy and PyArrow, which `to_sandag.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim==1.6.0
   ```

2. **Get the SANDAG example.** It is not in `activitysim create`; it lives in its own repository. Clone the release that pairs with ActivitySim 1.6 (about 600 MB, most of it skims):

   ```
   git clone --depth 1 --branch v1.6.0 https://github.com/ActivitySim/sandag-abm3-example.git
   ```

3. **Download the California file**, [`2024_06_california.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_06_california.zip), from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave it zipped.

4. **Download the California PUMS files** of the release's PUMS vintage, the ACS 2020–2024 5-year PUMS: [`csv_hca.zip`](https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_hca.zip) (households, 99 MB) and [`csv_pca.zip`](https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_pca.zip) (persons, 268 MB). Leave them zipped. The model reads three PUMS fields the release does not carry: building type (`BLD`), industry (`NAICSP`) and SOC occupation (`SOCP`; the release has the Census `OCCP` code, not SOC). The converter takes them from each record's PUMS source.

5. **Convert it.** From the folder that holds `sandag-abm3-example/` and the zips, with this folder's `to_sandag.py` and `block_group_to_maz.csv` copied alongside:

   ```
   python to_sandag.py --zip 2024_06_california.zip \
       --pums-households csv_hca.zip --pums-persons csv_pca.zip \
       --land-use sandag-abm3-example/data/land_use.csv \
       --out sandag-abm3-example/data_acsdp
   ```

   It reads San Diego County, keeps the households in the example's MGRAs, and writes `households.csv` and `persons.csv` to `sandag-abm3-example/data_acsdp/`. It takes about 25 seconds and prints `wrote 55,104 households and 84,472 persons in 679 zones to sandag-abm3-example/data_acsdp`. The example's `land_use.csv` (its households and population by MGRA) stays as it is, so our households can land in a few MGRAs where it has none, and the reverse.

6. **Run the model.** Copy this folder's `np_nan_fix/` into `sandag-abm3-example/` first. ActivitySim 1.6.0 needs NumPy 2, but its school escorting model uses `numpy.NaN`, which NumPy 2 removed; without the fix the run stops in `school_escorting` with `AttributeError: np.NaN was removed in the NumPy 2.0 release`. This happens with the example's own population too. The fix is proposed upstream in [ActivitySim PR #1158](https://github.com/ActivitySim/activitysim/pull/1158).

   ```
   cd sandag-abm3-example
   activitysim run -c configs/common -c configs/resident -d data_acsdp -d data \
       -o output_acsdp --ext extensions --ext np_nan_fix --households_sample_size 0
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. The example's own population stays in `data/`; run the same command with `-d data -o output` to compare against it.

   The example's settings simulate a random sample of 100 households. `--households_sample_size 0` runs them all. The example's README shows a multiprocess command with `-s settings_mp.yaml`; we ran only the single-process settings above.

### The full SANDAG region

`block_group_to_maz.csv` covers all of San Diego County. For a run over the whole region, leave out `--land-use`: the converter writes every county household, about 1.28 million records, placed in MGRAs. The example's full-region data is a separate download (see the example's `exercise.py`). We have run only the 862-MGRA test data.

## Expected results

Each run of the steps above took about 17 minutes on a laptop: ActivitySim runs on one processor core with these settings. Following these steps reproduces these numbers exactly. A different `--seed` for `to_sandag.py` draws different zones and changes them slightly.

| Result, all households in the test data | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Households, including group-quarters residents | 55,269 | 55,104 |
| Group-quarters residents | 5,616 | 6,240 |
| Persons | 87,524 | 84,472 |
| Persons per household | 1.58 | 1.53 |
| Workers per household (full- or part-time persons) | 1.04 | 0.98 |
| Vehicles per household (simulated) | 1.05 | 1.11 |
| Median household income, 2022 dollars, excluding group quarters | $91,545 | $91,507 |
| Workers who work from home, % | 8.8 | 8.6 |
| Tours per person | 1.39 | 1.37 |
| Trips per person | 3.79 | 3.72 |

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Walk | 55.4 | 55.0 |
| Drive alone | 25.4 | 26.6 |
| Shared ride | 14.3 | 13.2 |
| Bike | 2.7 | 3.2 |
| Transit | 1.1 | 1.2 |
| Taxi or ride-hailing | 0.9 | 0.5 |
| School bus | 0.2 | 0.1 |

Every destination in the test data is one of its 862 MGRAs or 12 external stations, so tours are short and walking is most of them. These mode shares describe the test data, not the San Diego region.

Both runs write three `ERROR` lines to the log, with either population: two about saving school-escorting checkpoint files, one about `parent_tour_num.dtype`. They do not stop the run.

## How the conversion works

**Zones.** Each household is placed in one MGRA. Its block group's shares in `block_group_to_maz.csv` are the chances of each MGRA, and a random draw keyed on the `household_id` picks one. The same inputs always give the same MGRAs; `--seed` changes the draw.

MGRA and block boundaries often do not line up: 43% of populated 2020 blocks overlap two or more MGRAs. So the file does not place whole blocks. It cuts each 2020 block by the MGRA polygons and splits the block's 2020 population and housing units among the pieces. A piece's weight is its MGRA's population in SANDAG's 2025 estimates (published with the polygons) times the share of the MGRA's area that lies in the piece. So a block's people go to the MGRAs where SANDAG puts people, not to parks or industrial land. Pieces that would get less than 1% of a block's people and housing units are dropped, and the rest are scaled up to the block's full count. Where every MGRA a block touches has no SANDAG population (1,814 blocks with 9,485 people), the block is split by area. A block group's share of an MGRA is its share of the block group's 2020 population (housing units if it has no population). The file has 2,057 block groups in 19,114 MGRAs.

We checked the zone match three ways. The polygons' MGRA ids line up with the example's: all 862 MGRAs in the example's `land_use.csv` exist in the layer, and each lies inside the TAZ that `land_use.csv` gives it in SANDAG's [TAZ15 layer](https://geo.sandag.org/server/rest/services/Hosted/TAZ15/FeatureServer/0). The example's population by MGRA correlates 0.90 with SANDAG's 2025 estimates on the polygons. And the example's households by MGRA correlate 0.89 with the 2020 housing units this file puts in each MGRA. This check is not independent of the second, because the file splits blocks by SANDAG's population.

**Households.**

| Example column | From |
| :--- | :--- |
| `hhid` | A number from 1, in `household_id` order |
| `mgra` | The drawn MGRA |
| `hinc` | `household_income` in 2022 dollars, the model's base year: times 292.655 / 313.689, the U.S. CPI-U annual averages for 2022 and 2024. Losses become 0. Pass `--income-factor` for another release year. |
| `hworkers` | Persons with `pemploy` 1 or 2 |
| `veh` | `household_vehicles` |
| `persons` | Number of persons |
| `hht` | `pums_hht` |
| `bldgsz` | PUMS `BLD`, units in structure, from the household's PUMS record |
| `unittype` | 0 for households, 1 for group quarters |
| `poverty` | `hinc` over the 2020 federal poverty guideline for the household's size: $12,760 plus $4,480 per person after the first. The example's population uses the same formula. |

Group-quarters residents become one-person households with `unittype` 1, `hht` 0, `bldgsz` 0, `hinc` 0, `veh` 0 and `poverty` 0.

The model simulates vehicle ownership itself, so `veh` is not used in the run. Of these columns the model uses `bldgsz` only to tell detached single-family homes (2) from all other housing, in vehicle ownership.

**Persons.** `perid` numbers persons from 1, by household and `person_number`. `pnum` is `person_number`, and `sex` is 1 for `m` and 2 for `f`. The example's employment, student and person-type codes come from `age` and the PUMS codes:

Each code takes the value of the first rule that matches.

`pemploy`, employment status:

| Rule | Value |
| :--- | :--- |
| `age` under 16 | 4, under 16 |
| `pums_esr` 3 (unemployed) or 6 (not in labor force) | 3, not employed |
| `pums_wkhp` 35+ hours a week | 1, full-time |
| everyone else | 2, part-time |

`pstudent`, student status:

| Rule | Value |
| :--- | :--- |
| `pemploy` 1 and `age` 16+ | 3, not a student |
| `pums_schg` 01–14 (preschool through grade 12) | 1, pre-K to grade 12, if `age` 19 or under; else 2, college |
| `pums_schg` 15–16 (college or graduate school) | 2, college, if `age` 16+; else 1, pre-K to grade 12 |
| `age` under 16 | 1, pre-K to grade 12 |
| everyone else | 3, not a student |

`ptype`, person type:

| Rule | Value |
| :--- | :--- |
| `pstudent` 1 and `pemploy` not 1 | 8, preschool, if `age` under 6; 6, driving-age student, if `age` 16+; else 7, non-driving student |
| `pstudent` 2 and `pemploy` not 1 | 3, college student |
| `pemploy` 1 | 1, full-time worker |
| `pstudent` 3 and `pemploy` 2 | 2, part-time worker |
| `pstudent` 3 and `age` 65+ | 5, non-working senior |
| `pstudent` 3 and `age` under 6 | 8, preschool |
| everyone else | 4, non-working adult |

`educ`, educational attainment, 0 under age 18, as in the example's persons file; else one of the three codes SANDAG documents: 1 for `No diploma`, 9 for `High school diploma` or `Associate's degree`, and 13 for a bachelor's degree or higher. The model only counts high school graduates (`educ` 9+), and no model step uses that count.

`soc2`, occupation: the first two digits of PUMS `SOCP` from the person's PUMS record; 0 if empty. SOC 99 is "unemployed, last worked 5 or more years ago". The model groups workers into seven occupations with it, and chooses their workplaces separately for each.

`naics2_original_code`, industry, from PUMS `NAICSP`, coded as in the example: `0` if empty; `99` for `999920` (unemployed, last worked 5 or more years ago); `MIL` for the armed forces (`92811P1` to `92811P7`); `3M` and `4M` for manufacturing and retail with no detail (`3MS`, `4MS`); `721` and `722` for accommodation and food services; else the first two digits. Work from home, telecommuting and transit pass subsidy use it.

`pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html). To use different rules, edit `code_persons` and `naics2` in `to_sandag.py`.

## How it differs from the example's population

The example's synthetic population comes with SANDAG's ABM3, for its 2022 base year. The ACS Digital Population represents 2020–2024. The two are close on households, income and travel; these are the differences:

* **Fewer persons, because no household has more than 7 people.** The example has 330 households of 8 or 11 people, holding 3,297 persons. Without them the example would have 84,227 persons, slightly fewer than our 84,472. See [Known characteristics](../../README.md#known-characteristics).
* **Workers per household as an input.** In the example, `hworkers` is 0 for 76% of non-group-quarters households, while its persons file has a full- or part-time worker in 74% of them. The converter counts persons with `pemploy` 1 or 2, so our input averages 0.98 workers per household against the example's 0.41. Vehicle ownership, daily activity patterns, joint tours, school escorting and several other steps read this count.
* **More vehicles.** The model gives our households 1.11 vehicles on average, against 1.05; 19% of our non-group-quarters households have no vehicle, against 24%. Our population has more two-person households (37% against 32%), and the model gives one-person households more vehicles (0.81 against 0.73), in line with their higher worker count.
* **More group-quarters residents.** 6,240 against 5,616.
* **Group-quarters residents have no income.** The example's have incomes (median $2,261); ours have `hinc` 0 and `poverty` 0.
* **Group-quarters residents are placed like households.** A facility's residents can land in any MGRA of its block group, including MGRAs with no group quarters.
* **Income is the same.** The median non-group-quarters household earns $91,507 in 2022 dollars against the example's $91,545, and the share above $150,000 is 29.6% against 29.3%.

What we did not test: the multiprocess settings, the full-region data, other seeds, and runs with sharrow turned on. The model also reads industry and occupation; we took them from PUMS records and compared their distributions with the example's, but not with an outside source.

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
