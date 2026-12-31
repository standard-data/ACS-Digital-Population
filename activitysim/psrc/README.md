<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# ActivitySim PSRC example on the ACS Digital Population

This folder runs ActivitySim's Puget Sound example model, `placeholder_psrc`, with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example uses the Puget Sound Regional Council's (PSRC) zones for King, Kitsap, Pierce and Snohomish counties, Washington. It is a two-zone model: households live in microzones (MAZ), and each MAZ sits inside one of PSRC's 3,700 travel analysis zones (TAZ). Its model files start from ActivitySim's MTC example: they use the same input columns and codes, and most of its expression files are the same as the MTC example's. The `placeholder_psrc` example covers 27 zones and 487 microzones in Seattle's Magnolia, Interbay and north Queen Anne neighborhoods.

| File | What it is |
| :--- | :--- |
| `to_psrc.py` | Converts the release's Washington files to the example's `households.csv` and `persons.csv`. |
| `block_group_to_taz.csv` | Share of each Puget Sound block group's 2020 population in each [PSRC zone](https://services6.arcgis.com/GWxg6t7KXELn1thE/arcgis/rest/services/Transportation_Analysis_Zones_2010/FeatureServer/0). Each 2020 Census block goes to the zone that contains its internal point; blocks in the 256 zones the whole-region example leaves out go to the nearest kept zone. It covers the 3,444 zones of the whole-region example. |

Tested with ActivitySim 1.6.0 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas and NumPy, which `to_psrc.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim==1.6.0
   ```

2. **Create the PSRC example.** This copies the example's configuration, zones and skims into `placeholder_psrc/`.

   ```
   activitysim create -e placeholder_psrc -d .
   ```

3. **Download the Washington file**, [`2024_53_washington.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_53_washington.zip), from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave it zipped.

4. **Convert it.** From the folder that holds `placeholder_psrc/` and the zip, with this folder's `to_psrc.py` and `block_group_to_taz.csv` copied alongside:

   ```
   python to_psrc.py --zip 2024_53_washington.zip \
       --land-use placeholder_psrc/data/land_use.csv \
       --out placeholder_psrc/data_acsdp
   ```

   It reads the four Puget Sound counties, keeps the households in the example's 27 zones, and writes `households.csv` and `persons.csv` to `placeholder_psrc/data_acsdp/`. It prints `wrote 17,791 households and 35,799 persons in 482 MAZs of 27 TAZs to placeholder_psrc/data_acsdp`.

5. **Run the model.**

   ```
   cd placeholder_psrc
   activitysim run -c configs -d data_acsdp -d data -o output_acsdp --households_sample_size 0
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. The example's own population stays in `data/`; run `activitysim run -c configs -d data -o output --households_sample_size 0` to compare against it.

   The example's settings simulate a random sample of only 100 households. `--households_sample_size 0` runs them all.

### Other PSRC examples

`placeholder_psrc_seattle` (781 zones, 8,400 microzones) and `placeholder_psrc_full` (3,444 zones, 43,589 microzones) use the same zones, configuration and population format. The converter works for them: point `--land-use` at that example's `data/land_use.csv`. For `placeholder_psrc_seattle` it prints `wrote 388,651 households and 750,665 persons in 8,350 MAZs of 773 TAZs to placeholder_psrc_seattle/data_acsdp`.

We could not run `placeholder_psrc_seattle` with ActivitySim 1.6.0, with either population. Its `land_use.csv` has `-1` in every microzone for five employment columns (`HEREMPN`, `FPSEMPN`, `OTHEMPN`, `AGREMPN`, `MWTEMPN`) and for `COLLPTE`. The trip destination model takes the logarithm of 1 plus size terms built from these columns. Many size terms are below -1, so the model gets invalid utilities. The tour-level location models drop zones with size terms of zero or less; trip destination does not. In a test with 5,000 households, it skipped 42% of them and stopped at `trip_destination`, where ActivitySim 1.6.0 stops once more than 0.1% of households are skipped. PSRC's input script (`scripts/create_activitysim_inputs.py` in [psrc/psrc_activitysim](https://github.com/psrc/psrc_activitysim)) fills columns missing from its data with -1. The whole-region example's `land_use.csv` has the same `-1` columns. We did not try to run it. The small `placeholder_psrc` example has real values in these columns and runs.

## Expected results

Each run of the steps above took about 3 minutes on a laptop: ActivitySim runs on one processor core with these settings. Following these steps reproduces these numbers exactly. A different `--seed` for `to_psrc.py` draws different zones and changes the ACS Digital Population column slightly.

| Result, all households | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Households | 14,871 | 17,791 |
| Persons | 31,453 | 35,799 |
| Persons per household | 2.12 | 2.01 |
| Workers per household | 1.29 | 1.25 |
| Vehicles per household | 1.79 | 1.66 |
| Median household income (ours in 2015 dollars; the example's unadjusted, 2013–2017) | $113,000 | $108,850 |
| Tours per person | 1.36 | 1.35 |
| Trips per person | 3.37 | 3.36 |

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Drive alone | 36.8 | 34.5 |
| Walk | 29.5 | 31.0 |
| Shared ride | 27.8 | 28.4 |
| Bike | 3.4 | 3.6 |
| Taxi or ride-hailing | 2.5 | 2.6 |
| Transit | 0.0 | 0.0 |

Vehicles per household are the model's own choices (its auto ownership step), not the input `VEHICL`. This example's model chose no transit tours with either population; we did not find out why. The example's own test results in ActivitySim have no transit trips either, and in its skims only walk to local bus has travel times.

## How the conversion works

**Zones.** Each household is placed in one PSRC zone, then in one microzone of that zone. Its block group's shares in `block_group_to_taz.csv` are the chances of each zone, and a random draw keyed on the `household_id` picks one. A second draw, also keyed on the `household_id`, picks a microzone of that zone. The chances of each microzone are its share of the zone's households (`TOTHH`) in the example's `land_use.csv`. The same inputs always give the same zones; `--seed` changes both draws.

We found no public map of PSRC's microzones, so the microzone is not placed from a map. A household's microzone follows the example's household counts within its zone. The zone itself comes from the map.

**Households.**

| Example column | From |
| :--- | :--- |
| `HHID` | A number in `household_id` order, counted over the four counties before the example's zones are kept, so it does not start at 1 |
| `MAZ` | The drawn microzone |
| `income` | `household_income` in 2015 dollars: times 237.017 / 313.689, the U.S. CPI-U annual averages for 2015 and 2024. Losses become 0, as in the example. Pass `--income-factor` for another release year. |
| `PERSONS` | Number of persons |
| `HHT` | `pums_hht` |
| `VEHICL` | `household_vehicles` |
| `workers` | Persons with `pemploy` 1 or 2 |

Group-quarters residents become one-person households with `HHT` 0, `income` 0 and `VEHICL` 0.

**Why 2015 dollars.** The example's incomes are PUMS household incomes from ACS 2013–2017 records, not adjusted for inflation: 99% are whole multiples of $10, as PUMS reports them, and none are negative. Each is in the dollars of its own survey year. 2015 is the middle of those years and the average survey year of the example's households.

**Persons.** `PERID` numbers persons from 1, by household and `person_number`. `PNUM` is `person_number`, and `sex` is 1 for `m` and 2 for `f`. The example's employment, student and person-type codes come from `age` and the PUMS codes. The rules follow the example's own population, where person type is set by age first: preschool is under 5, school child 5 to 15, driving-age student 16 to 18, and university student 19 and over.

Each code takes the value of the first rule that matches.

`pemploy`, employment status:

| Rule | Value |
| :--- | :--- |
| `age` under 16 | 4, under 16 |
| `pums_esr` 3 (unemployed) or 6 (not in labor force) | 3, not employed |
| `pums_wkhp` empty or 0, or `pums_wkhp` 35+ hours a week and `pums_wkwn` 31+ weeks | 1, full-time |
| everyone else | 2, part-time |

`ptype`, person type:

| Rule | Value |
| :--- | :--- |
| `age` under 5 | 8, preschool |
| `age` under 16 | 7, school child |
| `pemploy` 1 | 1, full-time worker |
| attending school (`pums_schg` not empty) and `age` 18 or under | 6, driving-age student |
| attending school | 3, university student |
| `pemploy` 2 | 2, part-time worker |
| `age` 65+ | 5, retired |
| everyone else | 4, non-worker |

`pstudent`, student status:

| Rule | Value |
| :--- | :--- |
| `ptype` 6 or 7 | 1, grade or high school |
| `ptype` 3 | 2, university |
| everyone else | 3, not a student |

Preschool children get `pstudent` 3, as in the example; the model itself lets them attend preschool. `pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html). To use different rules, edit `code_persons` in `to_psrc.py`.

## How the zones were checked

The example uses PSRC's own zone and microzone numbers. Every one of the whole-region example's 43,589 microzones is in PSRC's parcel-to-microzone table, in its [ActivitySim repository](https://github.com/psrc/psrc_activitysim), and sits in the same zone there. That table uses zones 1 to 3,700, the same numbers as PSRC's published zone map.

Across the 3,444 zones, the example's households per zone and the 2020 Census housing units per zone in `block_group_to_taz.csv` have a correlation of 0.98. The median zone has 7% more 2020 housing units than example households.

The whole-region example leaves out 256 of PSRC's 3,700 zones: the ones with no households in its population. `block_group_to_taz.csv` leaves them out too. Their 22,785 residents in 2020, 0.5% of the region, are placed in the nearest zone that is kept. 18,584 of them live in zones with more than 5 people per housing unit or no housing at all, which points to group quarters such as prisons and dormitories.

## How it differs from the example's population

The example's synthetic population appears to represent PSRC's 2018 base year: its households are drawn from ACS 2013–2017 records, and PSRC's ActivitySim input script builds it from PSRC's 2018 synthetic population. The ACS Digital Population represents 2020–2024, so some differences reflect change between the two periods:

* **Group quarters.** The example's population has no group quarters: its households are all `HHT` 1 to 7, and its land use counts only household population. Ours includes 1,525 group-quarters residents in these zones as one-person households with `HHT` 0 and income 0. Most of the gap in persons per household and in median income comes from them. Without them, our 16,266 households have 2.11 persons each and a median income of $122,552 in 2015 dollars, against the example's 2.12 and $113,000.
* **More households.** Weighted by each block group's share in these zones, the ACS 2020–2024 estimates put 16,281 households here, 3% more than the 15,820 2020 Census housing units. Our 16,266 households are 9% more than the example's 14,871. The digital population matches the ACS estimates. See [Known characteristics](../../README.md#known-characteristics) on block-group margins of error.
* **A different age and work mix.** 17.1% of our persons are under 18 and 12.4% are 65 or older, against 12.8% and 8.7% in the example. We have fewer non-workers age 16–64 (8.3% of persons against 14.2%) and fewer part-time workers (9.6% against 14.8%). Age and sex are matched to ACS block-group totals; see the release's validation reports.
* **Fewer vehicles in the input.** Our households have 1.45 vehicles each in `VEHICL` (1.33 counting group-quarters residents as 0), against 2.00 in the example. The model replaces `VEHICL` with its own auto ownership choice, so this input does not reach the results above.
* **No household has more than 7 people.** See [Known characteristics](../../README.md#known-characteristics). In these zones the example has no household above 6 people either, so the cap makes no difference here. The Seattle example has households of up to 25.

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
