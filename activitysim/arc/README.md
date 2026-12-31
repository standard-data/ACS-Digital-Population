<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# ActivitySim ARC example on the ACS Digital Population

This folder runs ActivitySim's Fulton County example model, `prototype_arc_fulton`, with the ACS Digital Population in place of the example's own synthetic population. The example's zones, travel times (skims) and land use stay as they are. Only the households and persons change.

The example is built on the Atlanta Regional Commission's (ARC) activity-based model for the 21-county Atlanta region. It uses ARC's 5,922 model traffic analysis zones (MTAZ); the Fulton County example covers the 1,296 zones in Fulton County.

| File | What it is |
| :--- | :--- |
| `to_arc.py` | Converts the release's Georgia files to the example's `households.csv` and `persons.csv`. |
| `block_group_to_taz.csv` | Share of each block group's 2020 population in each [ARC model zone](https://services1.arcgis.com/Ug5xGQbHsD8zuZzM/arcgis/rest/services/MTAZ2020/FeatureServer/0), for the 21 counties of the ARC model region. Each 2020 Census block goes to the zone that contains its internal point. |

Tested with ActivitySim 1.6.0 and Python 3.11.

## Run it

1. **Install ActivitySim** in a new Python environment. It brings pandas and NumPy, which `to_arc.py` also uses.

   ```
   python -m venv venv
   source venv/bin/activate
   pip install activitysim==1.6.0
   ```

2. **Create the Fulton County example.** This downloads the example's configuration, zones, skims and population into `prototype_arc_fulton/`.

   ```
   activitysim create -e prototype_arc_fulton -d .
   ```

3. **Download the Georgia file**, [`2024_13_georgia.zip`](https://github.com/standard-data/ACS-Digital-Population/releases/download/2024/2024_13_georgia.zip), from this repository's [Releases](https://github.com/standard-data/ACS-Digital-Population/releases) page. Leave it zipped.

4. **Convert it.** From the folder that holds `prototype_arc_fulton/` and the zip, with this folder's `to_arc.py` and `block_group_to_taz.csv` copied alongside:

   ```
   python to_arc.py --zip 2024_13_georgia.zip \
       --land-use prototype_arc_fulton/data/land_use.csv \
       --out prototype_arc_fulton/data_acsdp
   ```

   It reads the 21 counties of the ARC region, keeps the households in the example's 1,296 zones, and writes `households.csv` and `persons.csv` to `prototype_arc_fulton/data_acsdp/`. It prints `wrote 462,532 households and 1,024,964 persons in 1,148 zones to prototype_arc_fulton/data_acsdp`. It takes about 30 seconds.

5. **Run the model.**

   ```
   cd prototype_arc_fulton
   activitysim run -c configs -d data_acsdp -d data -o output_acsdp --households_sample_size 100000
   ```

   ActivitySim looks for each input file in `data_acsdp` first, then in `data`. So it reads the households and persons from the ACS Digital Population, and everything else from the example. The results go to `output_acsdp/`. The example's own population stays in `data/`; run `activitysim run -c configs -d data -o output --households_sample_size 100000` to compare against it.

   The example's settings simulate only 100 households. `--households_sample_size 100000` simulates a random sample of 100,000 instead. To run them all, pass `--households_sample_size 0`.

### Other ARC examples

The same steps work for the 36-zone `prototype_arc` and the whole-region `prototype_arc_full`: create that example instead. For `prototype_arc`, point `--land-use` at its `data/land_use.csv`; the converter prints a line starting `wrote 23,053 households and 63,923 persons in 33 zones`. For `prototype_arc_full`, leave out `--land-use`; the converter writes every household in the region, `2,307,315 households and 6,090,800 persons in 5,582 zones`. We have run the model only on the Fulton County example.

## Expected results

Each run of the steps above took about 40 minutes on a laptop, with the two runs going at the same time: ActivitySim runs on one processor core with these settings. Following these steps reproduces these numbers exactly. A different `--seed` for `to_arc.py` draws different zones and changes them slightly. Both runs log `ERROR: parent_tour_num.dtype: int8`; it is ActivitySim's own message, appears with the example's population too, and does not stop the run.

| Result, 100,000 sampled households | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Persons | 226,730 | 221,954 |
| Persons per household | 2.27 | 2.22 |
| Workers per household | 1.22 | 1.23 |
| Vehicles per household (modeled) | 1.46 | 1.52 |
| Median household income, as the model computes it (`hincp` / 1.03154279) | $54,966 | $66,358 |
| Tours per person | 1.20 | 1.21 |
| Trips per person | 3.41 | 3.47 |

The ARC model chooses each household's vehicles itself (`auto_ownership_simulate`), so vehicles are a model result here, not an input. It compares incomes in 2010 dollars: it divides `hincp` by 1.03154279, a 2011-to-2010 dollar factor. The example's own `hincp` is unadjusted survey-year income (see below), so its median in this table is not exactly in 2010 dollars.

| Tour mode, % of tours | Example's population | ACS Digital Population |
| :--- | ---: | ---: |
| Drive alone | 38.8 | 42.2 |
| Shared ride | 40.2 | 38.8 |
| Walk | 7.9 | 7.7 |
| Transit | 7.4 | 6.0 |
| School bus | 4.4 | 4.1 |
| Bike | 1.3 | 1.2 |

## How the conversion works

**Zones.** Each household is placed in one ARC zone. Its block group's shares in `block_group_to_taz.csv` are the chances of each zone, and a random draw keyed on the `household_id` picks one. The same inputs always give the same zones; `--seed` changes the draw.

The ARC examples have one zone system. Their households and persons name the zone column `maz`, but it holds the same zone as the land use `zone_id`: the ARC model zone, `MTAZ10` in ARC's layer.

**Households.**

| Example column | From |
| :--- | :--- |
| `household_id` | A number in `household_id` order, counted across the 21-county region, so the Fulton County file does not start at 1 |
| `maz` | The drawn zone |
| `np` | Number of persons |
| `nwrkrs_esr` | Persons with `pums_esr` 1, 2, 4 or 5 (employed) |
| `hincp` | `household_income` in 2011 dollars: times 224.939 / 313.689, the U.S. CPI-U annual averages for 2011 and 2024. Pass `--income-factor` for another release year. |
| `hht` | `pums_hht` |

Group-quarters residents are left out: the example's own population has none (its `type` column is 1, housing unit, for every household). Pass `--group-quarters` to write them as one-person households with `hht` 4 (man living alone) or 6 (woman living alone) and `hincp` 0. We have not run the model with them.

**Persons.** `person_id` numbers persons by household and `person_number`, counted like `household_id`. `sporder` is `person_number`, `agep` is `age`, and `sex` is 1 for `m` and 2 for `f`. `esr` is `pums_esr` and `wkhp` is `pums_wkhp`. As in the example, an empty value is written as -9.

The example reads the PUMS codes of 2007–2011. Two of them have changed since, so they are converted:

`wkw`, weeks worked in the past 12 months, from `pums_wkwn` (weeks):

| `pums_wkwn` | `wkw` |
| :--- | :--- |
| 50–52 | 1 |
| 48–49 | 2 |
| 40–47 | 3 |
| 27–39 | 4 |
| 14–26 | 5 |
| 1–13 | 6 |
| empty (did not work) | -9 |

`schg`, grade attending, from `pums_schg`:

| `pums_schg` | `schg` |
| :--- | :--- |
| 01, preschool | 1 |
| 02, kindergarten | 2 |
| 03–06, grades 1–4 | 3 |
| 07–10, grades 5–8 | 4 |
| 11–14, grades 9–12 | 5 |
| 15, college undergraduate | 6 |
| 16, graduate or professional school | 7 |
| empty (not attending) | -9 |

`pecasOcc`, the model's occupation group, from `pums_occp` for employed persons (`pums_esr` 1, 2, 4 or 5). It is 0 for everyone else.

| `pums_occp` | `pecasOcc` |
| :--- | :--- |
| 0010–2599: management, business, computer, engineering, science, social service, legal, education | 1, white collar |
| 2600–2999: arts, design, entertainment, sports, media | 2, service |
| 3000–3699: healthcare | 3, health |
| 3700–3999: protective service | 2, service |
| 4000–4199: food preparation and serving | 4, retail and food |
| 4200–4699: building and grounds, personal care | 2, service |
| 4700–4999: sales | 4, retail and food |
| 5000–5999: office and administrative support | 1, white collar |
| 6000–9830: farming, construction, maintenance, production, transportation, military | 5, blue collar |

These ranges come from the example's own `persons.csv`: there every occupation code (`occp02`, `occp10`) belongs to exactly one `pecasOcc`, and the groups follow these ranges. The 2018 occupation codes in the release keep the same ranges for these groups.

The model works out employment, student and person type itself (`configs/annotate_persons.csv`), from `agep`, `esr`, `wkw`, `wkhp`, `schg` and `pecasOcc`. For example, a full-time worker is 16 or older, works 35+ hours a week (`wkhp`), worked 27+ weeks (`wkw` 1–4), and is not unemployed or out of the labor force (`esr` not 3 or 6). A worker is anyone with `pecasOcc` 1–5. To use different rules, edit `code_persons` in `to_arc.py`.

`pums_*` codes are defined in the [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html).

## Zones

`block_group_to_taz.csv` uses ARC's "ARC Model Traffic Analysis Zones 2020" layer, field `MTAZ10`. Its zones are the example's zones:

* It has 5,922 zones, numbered 1 to 5,922, like `prototype_arc_full`'s `land_use.csv`.
* The zones of each county match the land use's `county` codes one for one. Fulton County is zones 1–1,296, which are the zones of `prototype_arc_fulton`.
* Each zone's area in acres matches the land use's `acres` to within one acre.
* Zone by zone, 2020 Census housing units correlate 0.96 with the land use's households.

A household drawn into a Fulton County zone can come from a block group across the county line: the 2010 zone edges and the 2020 blocks do not line up exactly. This applies to 494 people across the whole region.

## How it differs from the example's population

The example's synthetic population is built from 2007–2011 PUMS records. The ACS Digital Population represents 2020–2024, so some differences reflect change between the two periods:

* **Income is higher.** 48.0% of the households in the example's zones earn $100,000 or more in 2024 dollars ($71,708 in 2011 dollars). That matches the ACS 2020–2024 income estimates for Fulton County (47.9%; see [the county's validation report](../../2024/13_georgia/13121_fulton.md)). The example's population has 40.0% above that line (42.2% after the Census Bureau's adjustment to 2011 dollars, using the example's own `adjinc`). Its `hincp` is also the income as reported in the survey year, 2007 to 2011, without the Census Bureau's inflation adjustment.
* **Fewer transit tours.** With higher incomes the model gives more households a car: 10.4% have none, against 11.8% with the example's population. Households without a car make 45–49% of their tours by transit; other households make 3–4%. The ACS 2020–2024 estimates have 10.0% of Fulton County households without a car (9.5% in the ACS Digital Population's own vehicle counts, which this model does not read).
* **More households.** 462,532 households in the example's zones, against the example's 415,345.
* **No household has more than 7 people.** In the example's population, 1.1% of households have 8 or more. See [Known characteristics](../../README.md#known-characteristics).

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
