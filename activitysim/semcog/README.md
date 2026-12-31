<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# ActivitySim SEMCOG example on the ACS Digital Population

This folder runs ActivitySim's Southeast Michigan example model, `production_semcog`, with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example is built on the activity-based model of the Southeast Michigan Council of Governments (SEMCOG) for Livingston, Macomb, Monroe, Oakland, St. Clair, Washtenaw and Wayne counties. It is a two-zone model: 2,811 travel analysis zones (TAZ) for travel times, and 28,637 smaller micro-analysis zones (MAZ) where households live. The `production_semcog` example covers 51 TAZs and 184 MAZs in and around Ann Arbor, including the University of Michigan campus.

| File | What it is |
| :--- | :--- |
| `to_semcog.py` | Converts the release's Michigan file to the example's `households.csv` and `persons.csv`. |
| `block_group_to_taz.csv` | Share of each SEMCOG-region block group's 2020 population in each [SEMCOG zone](https://gis.semcog.org/server/rest/services/Hosted/2010_Traffic_Analysis_Zones/FeatureServer/3) (field `tdfm_tazid`). Each 2020 Census block goes to the zone that contains its internal point. |
| `configs_acsdp/settings.yaml` | The example's settings without its input checker. See step 6. |

Tested with ActivitySim 1.6.0 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas and NumPy, which `to_semcog.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim==1.6.0
   ```

2. **Create the SEMCOG example.** This copies the example's configuration, zones and skims into `production_semcog/`.

   ```
   activitysim create -e production_semcog -d .
   ```

3. **Download the Michigan file**, `2024_26_michigan.zip`, from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave it zipped.

4. **Download the Census Bureau's Michigan PUMS person file**, [`csv_pmi.zip`](https://www2.census.gov/programs-surveys/acs/data/pums/2024/5-Year/csv_pmi.zip) (70 MB), from the ACS 2020–2024 5-year PUMS. Leave it zipped. The SEMCOG model reads each worker's industry, which the release does not carry; the converter takes it from each person's PUMS record. See [How the conversion works](#how-the-conversion-works).

5. **Convert it.** From the folder that holds `production_semcog/` and the zips, with this folder's `to_semcog.py` and `block_group_to_taz.csv` copied alongside:

   ```
   python to_semcog.py --zip 2024_26_michigan.zip --pums csv_pmi.zip \
       --land-use production_semcog/data/land_use.csv \
       --out production_semcog/data_acsdp
   ```

   It reads the Washtenaw County file, keeps the households in the example's zones, and writes `households.csv` and `persons.csv` to `production_semcog/data_acsdp/`. It prints `wrote 17,157 households and 35,417 persons in 148 MAZs of 48 TAZs to production_semcog/data_acsdp`. It takes a few seconds.

6. **Run the model.** Copy this folder's `configs_acsdp` folder into `production_semcog/`, then:

   ```
   cd production_semcog
   activitysim run -e extensions -c configs_acsdp -c configs -d data_acsdp -d data -o output_acsdp --households_sample_size 0
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. `-e extensions` loads the example's university model steps.

   `configs_acsdp/settings.yaml` takes every setting from the example's `configs/settings.yaml` except the model list, which drops the first step, `input_checker`. That step stops the run unless each MAZ's households and population equal the totals in the example's `land_use.csv`, which were made from the example's own population. The converted files pass the checker's household and person checks, with the same two warnings as the example's own files (`children` is -9 for group quarters). No other step reads the checker's results.

   `--households_sample_size 0` simulates every household. The example's settings simulate a random sample of 100.

   The example's own population stays in `data/`; run `activitysim run -e extensions -c configs_acsdp -c configs -d data -o output --households_sample_size 0` to compare against it.

### The full SEMCOG example

For the whole-region `production_semcog_full`, create that example instead, and point `--land-use` at its `data/land_use.csv`. The converter then reads all seven counties and writes 1,980,132 households and group-quarters residents and 4,751,134 persons, in about a minute and under 3 GB of memory. We have run the converter on it, but not the model. We have not tried the example's multiprocess settings, `configs_mp`, either.

## Expected results

Each run of the steps above took about 3 minutes on a laptop: ActivitySim runs on one processor core with these settings. Following these steps reproduces these numbers exactly. A different `--seed` for `to_semcog.py` draws different zones and changes the ACS Digital Population column slightly.

Group-quarters residents count as one-person households, as in the model.

| Result, every household | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Households, including group quarters | 19,548 | 17,157 |
| Group-quarters residents | 4,695 | 1,386 |
| Persons | 35,769 | 35,417 |
| Persons per household | 1.83 | 2.06 |
| Workers per household | 1.01 | 1.10 |
| Workers per household, excluding group quarters | 1.22 | 1.16 |
| Vehicles per household | 0.95 | 1.02 |
| Vehicles per household, excluding group quarters | 1.23 | 1.10 |
| Median household income, 2019 dollars, excluding group quarters | $51,573 | $38,551 |
| Tours per person | 1.28 | 1.30 |
| Trips per person | 3.99 | 4.08 |

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Walk | 35.1 | 32.3 |
| Shared ride | 21.5 | 21.3 |
| Drive alone | 19.8 | 18.1 |
| Transit | 18.7 | 24.0 |
| Bike | 2.8 | 2.2 |
| School bus | 1.6 | 1.6 |
| Taxi or ride-hailing | 0.7 | 0.6 |

| Person type, % of persons | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Full-time worker | 36.0 | 28.1 |
| Part-time worker | 7.8 | 7.7 |
| University student | 31.5 | 40.2 |
| Non-worker | 9.0 | 7.8 |
| Retired | 5.0 | 5.7 |
| Driving-age student | 3.7 | 1.2 |
| School child | 3.6 | 6.0 |
| Preschool child | 3.3 | 3.2 |

## How the conversion works

**Zones.** Each household is placed in one TAZ, then in one MAZ of that TAZ. Its block group's shares in `block_group_to_taz.csv` are the chances of each TAZ. The MAZ shares come from the example's `land_use.csv`: each MAZ's `tot_hhs` for households, and its `grppop` for group-quarters residents. In a TAZ with no households (or no group quarters) in `land_use.csv`, MAZs are weighted by `tot_acres`. Two random draws keyed on the `household_id` pick the TAZ and the MAZ. The same inputs always give the same zones; `--seed` changes the draws.

SEMCOG publishes its TAZ polygons; we found no public MAZ polygons, so the crosswalk stops at TAZs. The zone polygons are SEMCOG's 2010 TAZs: their `tdfm_tazid` numbers 1 to 2,811 are the example's TAZ numbers. They match the example's `land_use.csv` in county for every zone, and in area the median zone's `tot_acres` is within 1% of its polygon area (correlation 0.9998). Five shoreline blocks (236 people) lie outside every zone polygon and go to the nearest zone. Households per TAZ in `land_use.csv` correlate 0.98 with 2020 Census housing units per TAZ in the crosswalk.

**Group quarters.** SEMCOG's population has non-institutional group quarters only, such as college dormitories (its `type` 3). The converter leaves out the release's institutional group-quarters residents, such as nursing-home and prison residents. Each non-institutional resident becomes a one-person household.

**Households.**

| Example column | From |
| :--- | :--- |
| `household_id` | A number from 1, in the release's `household_id` order |
| `persons` | Number of persons |
| `age_of_head` | `age` of person 1 |
| `race_id` | `race_id` of person 1 (see persons) |
| `cars` | `household_vehicles`; -9 for group quarters |
| `children` | Persons aged 17 or under. Group quarters: 1 if the resident is 17 or under, else -9 |
| `type` | 1 for households, 3 for group quarters |
| `hincp` | `household_income` in 2019 dollars: times 255.657 / 313.689, the U.S. CPI-U annual averages for 2019 and 2024. Group quarters: the resident's PUMS personal income, `PINCP` times `ADJINC`, in 2019 dollars; 0 under age 15. Pass `--income-factor` for another release year. |
| `adjinc` | 1000000: `hincp` is already in 2019 dollars |
| `hht` | `pums_hht`; 0 for group quarters |
| `maz`, `taz` | The drawn zones |

**Persons.** `person_id` numbers persons from 1, by household and `person_number`. `member_id` is `person_number`, `sex` is 1 for `m` and 2 for `f`, and `maz_seqid` and `zone_id` are the household's MAZ and TAZ. An empty `pums_*` field becomes -9, as in the example.

| Example column | From |
| :--- | :--- |
| `age` | `age` |
| `esr` | `pums_esr` |
| `wkhp` | `pums_wkhp` |
| `wkw` | `pums_wkwn` (weeks worked, 1–52) grouped into the PUMS weeks-worked codes used before 2019: 1 = 50–52 weeks, 2 = 48–49, 3 = 40–47, 4 = 27–39, 5 = 14–26, 6 = 1–13 |
| `schg` | `pums_schg` |
| `mil` | `pums_mil` |
| `race_id` | 3 if `hispanic`; else 1 for `white`, 2 for `black`, 4 for any other race |
| `naicsp` | PUMS `NAICSP`, industry |
| `industry` | SEMCOG's industry group of `naicsp`, as in the example: 1 agriculture and mining, 2 construction, 3 manufacturing, 4 wholesale, 5 retail, 6 transportation, 7 utilities, 8 information, 9 finance and real estate, 10 professional services, 11 management, 12 administrative services, 13 education, 14 health care and social assistance, 15 hospitals, 16 arts, accommodation and food, 17 other services, 18 public administration; 0 for none |
| `relate` | PUMS `RELSHIPP`, relationship to person 1, in the codes used before 2019 (`RELP`) |

The SEMCOG model turns these into its own employment, student and person-type codes (`pemploy`, `pstudent`, `ptype`) in `configs/annotate_persons.csv`. A full-time worker, for example, works 35 or more hours a week for 27 or more weeks a year (`wkw` 1–4).

`naicsp`, `relate` and the group-quarters income are not in the release. The converter joins each person to the PUMS person file on the household's `pums_serialno` and the person's `person_number`, and reads `NAICSP`, `RELSHIPP`, `PINCP` and `ADJINC`. Every person in the seven counties is found. Two of them change model results: the telecommuting model uses the first two digits of `naicsp`, and a group-quarters resident's income sets their income group and value of time. The model reads `race_id`, `relate`, `industry` and `adjinc` only in its input checker.

`pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html). To use different rules, edit `code_persons` in `to_semcog.py`.

## How it differs from the example's population

The example's synthetic population comes with SEMCOG's model. Its households are drawn from 2015–2019 PUMS records, and its incomes are those records' unadjusted `HINCP`, in dollars of each survey year. The incomes compared below apply each record's own `adjinc`, so both sides are in 2019 dollars. The ACS Digital Population represents 2020–2024. So some differences reflect change between the two periods:

* **Fewer group-quarters residents.** 1,386 against the example's 4,695, most of them University of Michigan dormitory residents. Two things add up here. First, the 2020 Census counts only 2,725 non-institutional group-quarters residents in the blocks of these 51 zones. Second, the crosswalk spreads each block group's residents over its zones by total 2020 population. The campus block group 261619801011 has 2,453 group-quarters residents and 690 households in the release. Its dormitory blocks lie in two zones, one inside the example and one outside, and its houses in two more outside. So about a third of its group-quarters residents land in zones of houses outside the example, and some of its households land in dormitory zones.
* **More households, with lower incomes.** 15,771 households against 14,853. More of them are headed by someone under 25 (34% against 30%), and 18% report under $10,000 a year (2019 dollars) against 13%. The median household income is $38,551 against $51,573. Excluding group quarters, our households also have fewer vehicles (1.10 against 1.23) and workers (1.16 against 1.22).
* **Fewer full-time workers, more university students.** The model calls a person a full-time worker only if they worked 27 or more weeks of the past year, and a working student who is not full-time a university student. Among working college students in these zones, 51% of ours worked under 27 weeks, against 32% in the example. That comes mostly from the local 2020–2024 PUMS records: in Washtenaw County's PUMS areas the share is 36–44% in 2022–2024 and 45–47% in 2020–2021. Ann Arbor's many students move the person-type mix more than most places would: 40% of persons in these zones are university students in our run. More university students means more school tours (33% of tours against 25%). University students also take transit for more of their tours (50% against 39%), which accounts for most of the higher transit share.
* **Group-quarters residents report less income.** A median of $6,278 (2019 dollars) against the example's $18,000.
* **No household has more than 7 people.** The example has 59 households of 8 or more, with 534 people. See [Known characteristics](../../README.md#known-characteristics).

For the whole region the two populations are close: 1,947,557 households against 1,889,267, 2.42 persons per household against 2.48, and a median household income of $63,212 against $68,070 (2019 dollars). The release has 32,575 non-institutional group-quarters residents in the region against the example's 48,941.

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
