<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# ActivitySim MWCOG example on the ACS Digital Population

This folder runs ActivitySim's Washington, DC example model, `prototype_mwcog`, with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example is built on the Gen3 activity-based model of the National Capital Region Transportation Planning Board (TPB) at the Metropolitan Washington Council of Governments (MWCOG). The model region covers the District of Columbia and parts of Maryland, Virginia and West Virginia with TPB's 3,722-zone travel analysis zone (TAZ) system: 3,669 land zones, 47 external stations (zones 3676 to 3722) and six unused zone numbers. The example covers 53 zones in central Washington, around the National Mall.

| File | What it is |
| :--- | :--- |
| `to_mwcog.py` | Converts the release's District of Columbia, Maryland, Virginia and West Virginia files to the example's households and persons files. |
| `block_group_to_taz.csv` | Share of each block group's 2020 population in each [TPB zone](https://gis.mwcog.org/wa/rest/services/RTDC/TAZ/MapServer/0) ("TAZ - TPB", the TPBTAZ3722 zone system), for the 26 counties and cities of the model region. Each 2020 Census block goes to the zone that contains its internal point. |
| `configs_fix/cdap_fixed_relative_proportions.csv` | A one-file fix to the example's configuration that lets it run on all its households. See [The configuration fix](#the-configuration-fix). |

Tested with ActivitySim 1.6.0 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas and NumPy, which `to_mwcog.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim==1.6.0
   ```

2. **Create the MWCOG example.** This downloads the example's configuration, zones and skims into `prototype_mwcog/`.

   ```
   activitysim create -e prototype_mwcog -d .
   ```

3. **Download the four state files** from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave them zipped.

   * [`2024_11_district_of_columbia.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_11_district_of_columbia.zip)
   * [`2024_24_maryland.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_24_maryland.zip)
   * [`2024_51_virginia.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_51_virginia.zip)
   * [`2024_54_west_virginia.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_54_west_virginia.zip)

   The 53-zone example only needs the District of Columbia, but the converter reads every county of the model region, so it asks for all four.

4. **Convert them.** From the folder that holds `prototype_mwcog/` and the zips, with this folder's `to_mwcog.py` and `block_group_to_taz.csv` copied alongside:

   ```
   python to_mwcog.py \
       --zip 2024_11_district_of_columbia.zip 2024_24_maryland.zip \
             2024_51_virginia.zip 2024_54_west_virginia.zip \
       --land-use prototype_mwcog/data/LU_taz3722_rnd91a_2018_adj_enrollment.csv \
       --out prototype_mwcog/data_acsdp
   ```

   It reads the 26 counties and cities of the model region, keeps the households in the example's 53 zones, and writes `combined_synthetic_hh_2018.csv` and `combined_synthetic_per_2018.csv` to `prototype_mwcog/data_acsdp/`. It prints `wrote 26,384 households and 34,362 persons in 33 zones to prototype_mwcog/data_acsdp (10,073 households outside the model region left out)`. 16 of the example's 53 zones have no residents. It takes under a minute.

5. **Run the model.** Copy this folder's `configs_fix/` into `prototype_mwcog/`, then:

   ```
   cd prototype_mwcog
   activitysim run -c configs_fix -c configs -d data_acsdp -d data -o output_acsdp --households_sample_size 0
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`, and for each configuration file in `configs_fix` first, then in `configs`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. The example's own population stays in `data/`; run `activitysim run -c configs_fix -c configs -d data -o output --households_sample_size 0` to compare against it.

   The example's settings simulate a random sample of 100 households. `--households_sample_size 0` runs them all instead: about 26,000 from the ACS Digital Population and 30,000 from the example's population.

### The full-region MWCOG example

`prototype_mwcog_full` runs the same model on all 3,722 zones. Create it instead and point `--land-use` at its `data/LU_taz3722_rnd91a_2018_adj_enrollment.csv`: the converter then writes every household in the region, about 2.9 million. We have not run it. Its skims hold 1,382 matrices of 3,722 by 3,722 zones, about 77 GB in memory; we ran on a laptop with 16 GB.

### The configuration fix

Run on all its households, ActivitySim 1.6.0's `prototype_mwcog` stops with an error in `mandatory_tour_frequency` (`IndexError: index -99 is out of bounds`), with its own population as well as with ours. The cause is in the example's daily activity pattern model (`cdap`). It chooses patterns jointly for five members of a household (up to two workers and three children first, then others at random) and gives every other member a pattern drawn from fixed shares by person type. Those shares do not depend on working from home. So a worker beyond those five who works from home can get a mandatory pattern, which the model's utilities rule out for the members it models jointly. That person has no usual work place, so every mandatory tour option is unavailable, and ActivitySim 1.6.0 stops at the skipped choice. In our runs it hit three people in 11-person households of the example's population, and one person in a 6-person household of ours. The same fix is in ActivitySim's SEMCOG example already, and we have proposed it for the MWCOG example in [ActivitySim PR #1157](https://github.com/ActivitySim/activitysim/pull/1157).

`configs_fix/cdap_fixed_relative_proportions.csv` is the example's file with the full-time and part-time worker rows each split in two. Workers who do not work from home keep the example's shares. Workers who work from home get no chance of a mandatory pattern, and their other two patterns keep their relative shares. Nothing else changes. The error needs a household of six or more people; the example's default 100-household sample runs without the fix on both populations.

## Expected results

Each run of the steps above took about 3 minutes on a laptop: ActivitySim runs on one processor core with these settings. Following these steps reproduces these numbers exactly. A different `--seed` for `to_mwcog.py` draws different zones and changes the ACS Digital Population column slightly.

| Result, all households in the 53 zones | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Households and group-quarters residents | 29,972 | 26,384 |
| Group-quarters residents | 8,204 | 5,574 |
| Persons | 40,137 | 34,362 |
| Persons per household | 1.34 | 1.30 |
| Workers per household | 0.85 | 0.87 |
| Vehicles per household, as modeled | 0.77 | 0.79 |
| Median household income, 2018 dollars, households only | $95,289 | $86,530 |
| Tours per person | 1.29 | 1.32 |
| Trips per person | 3.22 | 3.29 |

Group-quarters residents count as one-person households in every row but income. Vehicles are as chosen by the model's auto ownership step, which replaces the input `VEH`.

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Walk | 61.3 | 60.6 |
| Transit | 17.5 | 17.4 |
| Drive alone | 11.9 | 12.7 |
| Shared ride | 4.6 | 4.5 |
| Taxi or ride-hailing | 3.2 | 3.4 |
| Bike | 1.0 | 1.1 |
| School bus | 0.4 | 0.2 |

## How the conversion works

**Zones.** Each household is placed in one TPB zone. Its block group's shares in `block_group_to_taz.csv` are the chances of each zone, and a random draw keyed on the `household_id` picks one. The same inputs always give the same zones; `--seed` changes the draw.

The TPB zones cover 25 of the region's counties and cities whole, and Spotsylvania County, Virginia, only in part. In Spotsylvania, the blocks outside every zone are outside the model region. A block group's shares are of its whole 2020 population, so a Spotsylvania block group partly outside the region has shares that add up to less than 1, and one wholly outside is not in the file. Households drawn into the outside part, or living in a block group not in the file, are left out: 10,073 households, all in Spotsylvania. Elsewhere, the few blocks outside every zone (875 blocks with 2,913 people, along shorelines and county edges) go to the nearest zone. Block groups with no 2020 population or housing units are split by their number of blocks.

We checked the zone match against the example's full-region land use. Every one of the 3,669 polygons in the TPB layer has a zone id in the land use, and the 53 land-use zones without a polygon are external stations and unused ids with no households, people or jobs. The polygons' areas match the land use's `LANDAREA` (median ratio 1.000). Summed by zone, the 2020 Census population of the crosswalk has a correlation of 0.98 with the land use's 2018 `TOTPOP`, and its housing units 0.98 with the land use's `HH`.

**Households.** The example reads `combined_synthetic_hh_2018.csv`:

| Example column | From |
| :--- | :--- |
| `household_id` | A number from 1, in `household_id` order |
| `TAZ` | The drawn zone |
| `TYPE` | 1 for households, 3 for non-institutional group quarters |
| `NP` | Number of persons |
| `VEH` | `household_vehicles` |
| `HHT` | `pums_hht` |
| `hhincadj` | `household_income` in 2018 dollars: times 251.107 / 313.689, the U.S. CPI-U annual averages for 2018 and 2024. Pass `--income-factor` for another release year. |
| `workers` | Persons with `ESR` 1, 2, 4 or 5 |
| `has_children` | 1 if `household_children`, else 0 |

The example's population holds only households and non-institutional group quarters (`TYPE` 1 and 3), so institutional group-quarters residents are left out. Non-institutional ones become one-person households with `TYPE` 3, `VEH` -9, `has_children` -9, `hhincadj` 0, and `HHT` 4 for men and 6 for women, as in the example.

The example's incomes are 2014–2018 PUMS incomes adjusted with `ADJINC` to 2018 dollars: the ratios between its most common incomes and round numbers are exactly the five `ADJINC` factors of the 2014–2018 PUMS (1.070673, 1.061242, 1.054346, 1.035838, 1.013097).

**Persons.** The example reads `combined_synthetic_per_2018.csv`, with PUMS person fields. Empty fields become -9, as in the example's file.

| Example column | From |
| :--- | :--- |
| `person_id` | A number from 1, by household and `person_number` |
| `household_id` | The household's number |
| `TAZ` | The household's zone |
| `per_num` | `person_number` |
| `AGEP` | `age` |
| `SEX` | 1 for `m`, 2 for `f` |
| `WKHP` | `pums_wkhp` |
| `WKW` | `pums_wkwn` recoded to the older PUMS `WKW` weeks-worked groups: 50–52 weeks 1, 48–49 2, 40–47 3, 27–39 4, 14–26 5, 1–13 6 |
| `ESR` | `pums_esr` |
| `SCHG` | `pums_schg` |
| `MIL` | `pums_mil` |

The example derives its employment, student and person-type codes from these fields itself, in `configs/annotate_persons.csv`, so the converter does not code them. In short: a person 16 or older with `ESR` 3 or 6 is not employed; one working 35+ hours a week and 27+ weeks a year (`WKW` 1–4) is full-time; every other person 16 or older is part-time. `SCHG` 1–14 makes a grade-school student up to age 19 and a university student above it; `SCHG` 15–16 makes a university student from age 16. Full-time workers are never students, and every child under 16 counts as a grade-school student. The `pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html); `WKHP`, `ESR`, `SCHG` and `MIL` use the same codes in the 2014–2018 and 2020–2024 PUMS.

## How it differs from the example's population

The example's synthetic population comes with the Gen3 model and represents 2018. The ACS Digital Population represents 2020–2024, so some differences reflect change between the two periods:

* **Fewer group-quarters residents.** 5,574 against the example's 8,204. Most live in the same four zones in both (zones 35, 56, 57 and 58, around the George Washington University campus), but the ACS 2020–2024 estimates hold fewer of them there than the example's 2018 population.
* **Slightly fewer households.** 20,810 households, against the example's 21,768. Across the whole model region it is the other way round: 2,821,845 households against 2,704,396, and zone by zone the two correlate at 0.98.
* **Lower income in these zones, not in the region.** The median household income in the 53 zones is $86,530 in 2018 dollars, against the example's $95,289. Across the whole model region the two medians are close: $102,492 and $101,309.
* **Fewer vehicles in the input.** 60% of households in these zones have no vehicle in the ACS Digital Population, against 48% in the example's population. The model chooses each household's vehicles itself, and leaves 48% of the example's households and group-quarters residents and 45% of ours without a vehicle, so the input difference does not carry through.
* **No household has more than 7 people.** The example's population has 124 households of 6 or more people in these zones, some of 11; ours has 20, none above 7. Across the region, 1.5% of the example's households have 8 or more people. See [Known characteristics](../../README.md#known-characteristics).
* **No income for group-quarters residents.** The release has no income for group-quarters residents, so their `hhincadj` is 0. In the example's population they carry their own income, mostly small. The model puts all of ours, and 99% of the example's, in its lowest income group ($50,000 or less).

What we did not test: the full-region `prototype_mwcog_full`, the multiprocess `configs_mp` setup, and other `--seed` values.

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
