<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/motionworks-logo-white.png"><img src="assets/motionworks-logo.svg" alt="Motionworks" height="44"></picture></a>

# ACS Digital Population

The [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population) ACS Digital Population is a virtual representation of the population of the United States, built only from public U.S. Census Bureau data. A virtual person exists who is statistically representative of you and anyone else in the real population. You will not find an exact virtual copy of yourself within it, and because of this, it has the benefit of protecting individuals' privacy.

Every household and every person is represented individually, placed in a 2020 Census block group. The data is free to use under the [Open Database License](#license), and it is shaped to drop into activity-based travel models such as [ActivitySim](https://activitysim.github.io/).

> [!NOTE]
> **This is Motionworks' open-source Digital Population.** Motionworks also publishes [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population), a paid version released every year. It uses the same methods, with control totals from Claritas Pop-Facts in place of the ACS, and adds:
>
> * **Calendar-year estimates.** Each release represents one year, with releases from 2021 onward, rather than a five-year ACS period.
> * **Consumer segments.** Every household carries its Claritas PRIZM segment, and every person their Motionworks consumer segments, which join to [Popcast™ at Home](https://www.mworks.com/docs/popcast-at-home/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
> * **ZIP codes.** Each person's ZIP Code Tabulation Area, alongside the block group.
> * **Delivery** through Snowflake or cloud storage.
>
> [Contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population) to learn more.

Jump to:

* [Data dimensions](#data-dimensions)
* [Download](#download)
* [Schema](#schema)
* [Using it with ActivitySim](#using-it-with-activitysim)
* [Methodology](#methodology)
* [Validation](#validation)
* [License and attribution](#license)
* [About Motionworks](#about-motionworks)

# Data Dimensions

* **Availability.** One release, fitted to the most recent American Community Survey (ACS) 5-year estimates: 2020–2024.
* **Geographic coverage.** Residents of the 50 states and the District of Columbia, including people living in group quarters such as college dormitories, nursing homes and correctional facilities.
* **Zone system.** Residential locations are reported as 2020 U.S. Census block groups. Every release uses 2020 block groups. Connecticut's ACS data, published on planning regions from 2022 onward, is mapped back to 2020 block groups and counties.
* **Time period.** Each release is fitted to one ACS 5-year release and represents that five-year period. Release `2024` matches the ACS 5-Year 2020–2024 estimates. It is not projected forward to a later year.
* **Inputs.** Public Census Bureau data only: ACS 5-year summary tables, the ACS 5-year Public Use Microdata Sample (PUMS), and the 2020 Census redistricting data for group-quarters types.

# Download

The data is published as files on this repository's [Releases](../../releases) page. Each release covers one ACS 5-year release and holds one zip file per state:

```
Release 2024
  2024_06_california.zip
    06001_alameda_households.csv
    06001_alameda_persons.csv
    ...
    06073_san_diego_households.csv
    06073_san_diego_persons.csv
    ...
  2024_48_texas.zip
  ...
```

* Each zip holds two files per county: one row per household, and one row per person.
* File names start with the two-digit state or five-digit county FIPS code, followed by the name in lowercase ASCII. Use the code to identify a county: some names repeat within a state, such as Virginia's `51159_richmond` and `51760_richmond_city`.
* Files are UTF-8 CSV with a header row. Booleans are `true` or `false`. An empty field means no value.

The validation reports for each release live in this repository, in the folder for that release. See [Validation](#validation).

# Schema

## Households

| Name | Description | Type | Example |
| :--- | :--- | :--- | :--- |
| household_id | Unique identifier of the household: the 12-digit block group FIPS code, an underscore, and a number unique within the block group. Unique within a release. | string | 060730001001_17 |
| bg_geoid | 12-digit FIPS code of the 2020 Census block group where the household resides. The first 2 digits are the state and the first 5 the county. | string | 060730001001 |
| household_type | One of: `household`; `institutional group quarters` (e.g., correctional facilities, nursing homes); `non-institutional group quarters` (e.g., college dormitories, military barracks, group homes). Each group-quarters resident is a one-person record. | string | household |
| household_size | The number of people living in the household, 1 to 7 (see [Known characteristics](#known-characteristics)). | integer | 4 |
| household_income | Total household income in the past 12 months, in dollars of the last year of the ACS release (2024 dollars in release `2024`). PUMS incomes are adjusted with the Census Bureau's `ADJINC` factor. Can be negative for households reporting a loss. `-99999` for group quarters. | integer | 61743 |
| household_vehicles | Number of vehicles available to the household, as PUMS `VEH`: `0` through `5`, and `6` = 6 or more. `-999` for group quarters. | integer | 2 |
| household_children | Presence of one or more people under 18 in the household. False for group quarters. | boolean | true |
| household_owner | True if the housing unit is owner occupied (vs. rented). False for group quarters. | boolean | true |
| pums_hht | PUMS `HHT` household/family type. Empty for group quarters. | string | 1 |
| pums_serialno | PUMS `SERIALNO` of the household record this household was drawn from. Joins to the PUMS release in `pums_vintage` for any PUMS household field not included here. | string | 2022HU0412345 |
| pums_vintage | The PUMS release the household was drawn from. | string | 2024acs5 |

## Persons

| Name | Description | Type | Example |
| :--- | :--- | :--- | :--- |
| hhperson_id | Unique identifier of the person: household_id, an underscore, and the person number. Unique within a release. | string | 060730001001_17_2 |
| household_id | The person's household. Joins to the households file. | string | 060730001001_17 |
| person_number | PUMS `SPORDER`: person number within the household. `1` is the householder. | integer | 2 |
| age | Age in years, as PUMS `AGEP` (top-coded by the Census Bureau). | integer | 26 |
| gender | [Sex following the US Census Bureau's classification](https://www.census.gov/acs/www/about/why-we-ask-each-question/sex/): `m` = male, `f` = female. | string | f |
| race | [Race following US Census Bureau classifications](https://www.census.gov/acs/www/about/why-we-ask-each-question/race/): `white`, `black`, `native` (American Indian and Alaska Native), `asian`, `islander` (Native Hawaiian and Other Pacific Islander), `other`, `multiple`. | string | multiple |
| hispanic | [Hispanic origin following US Census Bureau classification](https://www.census.gov/acs/www/about/why-we-ask-each-question/ethnicity/). People who identify as Hispanic, Latino, or Spanish may be any race. | boolean | false |
| worker | At work in the ACS reference week, civilian or armed forces (PUMS `ESR` 1 or 4). | boolean | true |
| commute_to_work | Usual means of transportation to work: `car`, `transit`, `bicycle`, `walk`, `work at home`, `other`, or `not a worker`. | string | car |
| marriage_status | `married`, `widowed`, `divorced` (includes separated), or `never married`. | string | married |
| educational_attainment | Highest educational attainment: `No diploma`, `High school diploma`, `Associate's degree`, `Bachelor's degree`, `Graduate/Professional degree`, `Doctorate degree`. | string | Bachelor's degree |
| language | Language spoken at home: `English`, `Spanish`, `French, Haitian, Cajun`, `West Germanic`, `Korean`, `Chinese`, `Tagalog`, `Other`, or `None` (under age 5). | string | English |
| pums_esr | PUMS `ESR` employment status recode. Empty under age 16. | string | 1 |
| pums_wkhp | PUMS `WKHP` usual hours worked per week, past 12 months. | integer | 40 |
| pums_wkwn | PUMS `WKWN` weeks worked, past 12 months. | integer | 52 |
| pums_sch | PUMS `SCH` school enrollment. | string | 1 |
| pums_schg | PUMS `SCHG` grade level attending. | string | 15 |
| pums_mil | PUMS `MIL` military service. | string | 4 |
| pums_occp | PUMS `OCCP` occupation code. | string | 1021 |

The `pums_*` fields and `person_number` are copied unchanged from each person's PUMS record. They are not matched to block group totals; see [Methodology](#methodology). The [PUMS data dictionary](https://www.census.gov/programs-surveys/acs/microdata/documentation.html) for the release in `pums_vintage` defines every code.

# Using it with ActivitySim

**Worked examples.** Each folder under [`activitysim/`](activitysim/) runs one ActivitySim example model on this data, start to finish: install, convert, run, and the results to expect next to the example's own population.

| Folder | Region | Example run |
| :--- | :--- | :--- |
| [`mtc/`](activitysim/mtc/) | San Francisco Bay Area (MTC) | `prototype_mtc_sf`, San Francisco |
| [`arc/`](activitysim/arc/) | Atlanta (ARC) | `prototype_arc_fulton`, Fulton County |
| [`mwcog/`](activitysim/mwcog/) | Washington, DC (MWCOG) | `prototype_mwcog`, around the National Mall |
| [`psrc/`](activitysim/psrc/) | Seattle (PSRC) | `placeholder_psrc`, Magnolia and Queen Anne |
| [`sandag/`](activitysim/sandag/) | San Diego (SANDAG) | `sandag-abm3-example` test area |
| [`semcog/`](activitysim/semcog/) | Southeast Michigan (SEMCOG) | `production_semcog`, Ann Arbor |

Each converter also works for the larger examples of its region; the folder's README says which ones we ran.

The general recipe:

ActivitySim reads one households table and one persons table for the model region. To build them, read the counties in your region and stack them:

```python
import zipfile
import pandas as pd

counties = ["06073_san_diego"]  # every county in your model region
z = zipfile.ZipFile("2024_06_california.zip")

households = pd.concat(
    pd.read_csv(z.open(f"{c}_households.csv"), dtype={"bg_geoid": str}) for c in counties
)
persons = pd.concat(
    pd.read_csv(z.open(f"{c}_persons.csv"), dtype={"pums_schg": str, "pums_occp": str})
    for c in counties
)
```

Then, for your model:

* **Zones.** Map `bg_geoid` to your model's zones (TAZ or MAZ) with a block group crosswalk.
* **Person types.** Employment, student and person-type codes can be derived from `age`, `pums_esr`, `pums_wkhp`, `pums_wkwn`, `pums_sch` and `pums_schg`, following your model's own rules.
* **Income year.** `household_income` is in dollars of the release's last ACS year. Convert it to the dollar year your model expects.
* **Anything else from PUMS.** Join `pums_serialno` (and `person_number`) back to the PUMS release named in `pums_vintage`.

# Methodology

A digital population, also called a "synthetic population", is a virtual representation of an actual population that can be used to analyze the behaviors of groups of people. It is simplified in the sense that it does not contain all possible population attributes, only those that are part of its design. It is microscopic, meaning that every person and household is represented individually. You will not find an exact virtual copy of yourself or anyone else within a digital population. Instead, it is statistically representative of you and everyone else in the real population.

To develop this digital population, Motionworks identifies the most important demographic variables on which to base it and how people in each of those demographics are distributed in each neighborhood (a Census block group). These demographics are called "controlled variables", and their block group totals are called "control totals". Here every control total comes from public Census Bureau tables.

Motionworks then draws on anonymized household and person records from the Census Bureau's Public Use Microdata Sample. These records include both the controlled variables and many other demographic variables (uncontrolled variables), so they carry the real-world correlations between all of them. Using an entropy maximization algorithm, Motionworks selects and weights these records until each block group's digital households and persons match its control totals as closely as possible. Here is a primer on [informational entropy](https://marketing.mworks.com/media/motionworks_methods/methods-people/rel_static/entropy.pdf) for those who are curious and want to dig in deeper.

Motionworks describes these methods in full in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).

## Controlled variables

| Variable | Census source | Level |
| :--- | :--- | :--- |
| Households | ACS B11001 | block group |
| Group-quarters residents: institutional, college housing, other non-institutional | ACS B01001 less B25008, split by the 2020 Census P5 group-quarters mix | block group |
| Population, sex and age | ACS B01001 | block group |
| Race by Hispanic origin | ACS B03002 | block group |
| Household income | ACS B19001 | block group |
| Household size | ACS B11016 | block group |
| Households with children under 18 | ACS B11005 | block group |
| Vehicles available | ACS B25044 | block group |
| Owner-occupied households | ACS B25003 | block group |
| Workers and means of transportation to work | ACS B08301 | block group |
| Workers age 16–64 and 65+ | ACS B08301 and B01001, with the tract's B08101 at-work rates | block group and tract |
| Marital status | ACS B12001 | block group |
| Educational attainment | ACS B15003 | block group |
| School enrollment: preschool, undergraduate, graduate | ACS B14007 | block group |
| Language spoken at home | ACS B16004, with the tract's C16001 shares for the detailed languages | block group and tract |

Everything else in the [schema](#schema) is uncontrolled: it comes with the PUMS records and keeps their real-world relationships to the controlled variables.

# Validation

Each release is validated against its control totals. The reports are Markdown files in this repository, in the folder for each release:

```
2024/
  VALIDATION.md                    national
  06_california/
    VALIDATION.md                  state
    06073_san_diego.md             county
```

**National level.** Charts compare total households and total population, and the distributions of household income, household size, vehicles, age and sex, and race and Hispanic origin, between the digital population and the ACS 5-year estimates. For each controlled variable, a chart shows the share of block groups where the digital count matches the ACS exactly, is off by 1, by 2 to 5, by 6 to 10, or by more than 10.

**State and county level.** For each controlled variable, a table gives the total over the state or county, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. Each state page also has boxplots of those differences, digital minus control: the box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

Motionworks also publishes annual [validation reports for Popcast™ Digital Pop](https://www.mworks.com/docs/popcast/validation/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).

## Known characteristics

* **Age heaping.** Because the ACS is self-reported, ages cluster on round numbers such as 30 and 60. The digital population inherits this from its PUMS records.
* **Household size is capped at 7.** The digital population draws only PUMS households of 1 to 7 people, so no household has 8 or more, and the "4 or more people" household-size control is met with households of 4 to 7. Nationally, households of 8 or more are 0.63% of all households and hold 2.3% of the people living in households (2020–2024 PUMS, weighted). In block groups where very large households are common, the household count still matches its control total but the population can fall short of it.
* **Block-group margins of error.** ACS block group estimates carry sampling error. The digital population matches the published estimates, not the true (unknown) counts.
* **Release-specific findings.** How closely each variable matches its control totals, and where it differs most, is reported in each release's `VALIDATION.md`.

# License

The ACS Digital Population is made available under the [Open Database License (ODbL) 1.0](LICENSE). Any rights in individual contents of the database are licensed under the [Database Contents License (DbCL) 1.0](LICENSE-DbCL).

In plain terms (the license text governs):

* **You may** use, copy and share the data, build on it, and use it in commercial work, including consulting and model development.
* **You must give credit.** Model results, reports and maps made from the data need an attribution notice.
* **You must share alike.** If you share the data, or a modified or derived version of it, you must share it under the ODbL.

## Attribution

Please credit the data like this:

> Contains Motionworks ACS Digital Population data, available under the Open Database License (ODbL) 1.0. https://github.com/standard-data/ACS-Digital-Population

The Digital Population is built from U.S. Census Bureau data. It is not a Census Bureau product, and the Census Bureau does not endorse it.

# About Motionworks

[Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population) provides campaign measurement and population intelligence. [Popcast](https://www.mworks.com/measurement/popcast/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population) measures where population cohorts spend their time, hour by hour, and [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population) is part of that family. Questions or feedback about this data: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
