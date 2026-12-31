<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../assets/motionworks-logo-white.png"><img src="../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Release 2024 validation

<picture>
  <source srcset="charts/dark/at_a_glance.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/at_a_glance.png" alt="ACS Digital Population 2024 at a glance" />
</picture>

The ACS Digital Population is a synthetic version of the United States population, built one person and one household at a time to match the Census Bureau's 2020–2024 American Community Survey (ACS) 5-year estimates in every block group. No one in it is a real person.

This page checks that it adds up, at two levels:

- **National.** Do the totals and distributions match the ACS?
- **Neighborhood.** In each of the 237,672 block groups with residents, does the digital population match that block group's ACS counts?

Each state page below goes one level further, to every county.

# Validation at National Level

The charts in this section compare the digital population with the sum of the ACS block-group estimates it was built to match.

## Total Households and Population

The digital population has **129,209,414 households**, **8,198,719 group-quarters residents** and **332,774,614 people**.

- Households are 78 above the ACS total of 129,209,336.
- Households and group-quarters residents together match the ACS exactly, in every block group. The digital population therefore has 78 fewer group-quarters residents than the ACS total of 8,198,797.
- People are 2,072,516 (0.62%) below the ACS total of 334,847,130. The digital population draws households of 1 to 7 people, so it cannot reach the ACS population in block groups where the ACS implies larger households; see [Known characteristics](../README.md#known-characteristics).

<picture>
  <source srcset="charts/dark/totals.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/totals.png" alt="Total households and people, digital population and ACS" />
</picture>

## Households by Income

The digital population matches the ACS in every income band, within 0.05 percentage points. Income is in 2024 dollars.

<picture>
  <source srcset="charts/dark/household_income.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/household_income.png" alt="Household income distribution, digital population and ACS" />
</picture>

## Households by Size and Vehicles

- **Household size.** 22.4% of digital households have four or more people, compared with 22.1% in the ACS. One-person households are 28.5% of the digital population and 28.7% of the ACS.
- **Vehicles.** Each vehicle category is within 0.2 percentage points of the ACS. 8.2% of digital households have no vehicle, compared with 8.4% in the ACS.

<picture>
  <source srcset="charts/dark/household_size_vehicles.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/household_size_vehicles.png" alt="Household size and vehicles available, digital population and ACS" />
</picture>

## Population by Age and Sex

The age pyramid shows the share of the population in each five-year age group, with the ACS shown as diamonds for comparison.

<picture>
  <source srcset="charts/dark/age_sex.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/age_sex.png" alt="Population pyramid by age and sex" />
</picture>

## Population by Race and Hispanic Origin

The Census Bureau treats race and Hispanic origin as separate questions. A person of any race can be Hispanic. Each bar shows the non-Hispanic share in the darker color and the Hispanic share in the lighter color. 19.1% of the digital population is Hispanic, compared with 19.3% in the ACS.

<picture>
  <source srcset="charts/dark/race_ethnicity.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/race_ethnicity.png" alt="Population by race and Hispanic origin, digital population and ACS" />
</picture>

# Validation at Neighborhood Level

Every block group is checked against its own ACS counts, one for each category of each controlled variable. A count is within tolerance when the digital population is within 5 of the ACS for a household count, or within 10 for a person count. Across all 19,726,776 block-group counts, 91.7% are within tolerance.

- 99.92% of block groups match their household count exactly, and 100.00% are within 5.
- 72.4% of block groups are within 10 people of their ACS population.

<picture>
  <source srcset="charts/dark/nbhd_by_size.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_by_size.png" alt="Accuracy by neighborhood size" />
</picture>

## Households and group quarters

<picture>
  <source srcset="charts/dark/nbhd_households_group_quarters.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_households_group_quarters.png" alt="Neighborhood accuracy: households and group quarters" />
</picture>

## Household size

<picture>
  <source srcset="charts/dark/nbhd_household_size.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_household_size.png" alt="Neighborhood accuracy: household size" />
</picture>

## Household income

<picture>
  <source srcset="charts/dark/nbhd_household_income.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_household_income.png" alt="Neighborhood accuracy: household income" />
</picture>

## Vehicles available

<picture>
  <source srcset="charts/dark/nbhd_vehicles_available.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_vehicles_available.png" alt="Neighborhood accuracy: vehicles available" />
</picture>

## Homeownership and children

<picture>
  <source srcset="charts/dark/nbhd_homeownership_children.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_homeownership_children.png" alt="Neighborhood accuracy: homeownership and children" />
</picture>

## Total population and sex

<picture>
  <source srcset="charts/dark/nbhd_total_population_sex.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_total_population_sex.png" alt="Neighborhood accuracy: total population and sex" />
</picture>

## Age

<picture>
  <source srcset="charts/dark/nbhd_age.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_age.png" alt="Neighborhood accuracy: age" />
</picture>

## Race and Hispanic origin

<picture>
  <source srcset="charts/dark/nbhd_race_hispanic_origin.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_race_hispanic_origin.png" alt="Neighborhood accuracy: race and hispanic origin" />
</picture>

## Work and commute

<picture>
  <source srcset="charts/dark/nbhd_work_commute.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_work_commute.png" alt="Neighborhood accuracy: work and commute" />
</picture>

## Marital status

<picture>
  <source srcset="charts/dark/nbhd_marital_status.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_marital_status.png" alt="Neighborhood accuracy: marital status" />
</picture>

## Language spoken at home

<picture>
  <source srcset="charts/dark/nbhd_language_spoken_at_home.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_language_spoken_at_home.png" alt="Neighborhood accuracy: language spoken at home" />
</picture>

## Educational attainment

<picture>
  <source srcset="charts/dark/nbhd_educational_attainment.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_educational_attainment.png" alt="Neighborhood accuracy: educational attainment" />
</picture>

## School enrollment

<picture>
  <source srcset="charts/dark/nbhd_school_enrollment.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/nbhd_school_enrollment.png" alt="Neighborhood accuracy: school enrollment" />
</picture>

# Validation by State

The share of block-group counts within tolerance ranges from 85.3% in Louisiana to 95.4% in Vermont. Select a state below for its full breakdown, with a page for each county.

<picture>
  <source srcset="charts/dark/state_map.png" media="(prefers-color-scheme: dark)" />
  <img src="charts/state_map.png" alt="Neighborhood accuracy by state" />
</picture>

| State | Block groups with residents (control / digital) | Households (control / digital) | Population (control / digital) | Validation |
| :--- | ---: | ---: | ---: | :--- |
| Alabama | 3,916 / 3,916 | 1,997,247 / 1,997,247 | 5,086,768 / 5,030,990 | [01_alabama/VALIDATION.md](01_alabama/VALIDATION.md) |
| Alaska | 503 / 503 | 270,533 / 270,533 | 735,706 / 728,853 | [02_alaska/VALIDATION.md](02_alaska/VALIDATION.md) |
| Arizona | 4,733 / 4,733 | 2,856,081 / 2,856,080 | 7,378,838 / 7,350,105 | [04_arizona/VALIDATION.md](04_arizona/VALIDATION.md) |
| Arkansas | 2,292 / 2,292 | 1,205,987 / 1,205,988 | 3,049,391 / 3,029,653 | [05_arkansas/VALIDATION.md](05_arkansas/VALIDATION.md) |
| California | 25,523 / 25,523 | 13,548,091 / 13,548,212 | 39,287,377 / 39,042,935 | [06_california/VALIDATION.md](06_california/VALIDATION.md) |
| Colorado | 4,037 / 4,037 | 2,374,218 / 2,374,219 | 5,862,189 / 5,850,425 | [08_colorado/VALIDATION.md](08_colorado/VALIDATION.md) |
| Connecticut | 2,703 / 2,703 | 1,434,007 / 1,434,006 | 3,624,508 / 3,607,828 | [09_connecticut/VALIDATION.md](09_connecticut/VALIDATION.md) |
| Delaware | 701 / 701 | 402,038 / 402,038 | 1,021,191 / 1,012,732 | [10_delaware/VALIDATION.md](10_delaware/VALIDATION.md) |
| District of Columbia | 554 / 554 | 324,491 / 324,491 | 681,294 / 675,866 | [11_district_of_columbia/VALIDATION.md](11_district_of_columbia/VALIDATION.md) |
| Florida | 13,299 / 13,299 | 8,752,810 / 8,752,821 | 22,416,077 / 22,211,841 | [12_florida/VALIDATION.md](12_florida/VALIDATION.md) |
| Georgia | 7,432 / 7,432 | 4,074,366 / 4,074,365 | 10,940,407 / 10,810,016 | [13_georgia/VALIDATION.md](13_georgia/VALIDATION.md) |
| Hawaii | 1,039 / 1,039 | 492,453 / 492,452 | 1,445,235 / 1,432,038 | [15_hawaii/VALIDATION.md](15_hawaii/VALIDATION.md) |
| Idaho | 1,278 / 1,278 | 713,005 / 712,995 | 1,934,262 / 1,926,450 | [16_idaho/VALIDATION.md](16_idaho/VALIDATION.md) |
| Illinois | 9,884 / 9,884 | 5,036,449 / 5,036,449 | 12,694,798 / 12,617,782 | [17_illinois/VALIDATION.md](17_illinois/VALIDATION.md) |
| Indiana | 5,273 / 5,273 | 2,716,009 / 2,716,009 | 6,851,073 / 6,815,540 | [18_indiana/VALIDATION.md](18_indiana/VALIDATION.md) |
| Iowa | 2,701 / 2,701 | 1,315,707 / 1,315,705 | 3,210,507 / 3,201,206 | [19_iowa/VALIDATION.md](19_iowa/VALIDATION.md) |
| Kansas | 2,430 / 2,430 | 1,174,060 / 1,174,060 | 2,947,197 / 2,936,547 | [20_kansas/VALIDATION.md](20_kansas/VALIDATION.md) |
| Kentucky | 3,548 / 3,548 | 1,814,469 / 1,814,469 | 4,534,824 / 4,518,353 | [21_kentucky/VALIDATION.md](21_kentucky/VALIDATION.md) |
| Louisiana | 4,265 / 4,265 | 1,804,780 / 1,804,779 | 4,611,961 / 4,531,981 | [22_louisiana/VALIDATION.md](22_louisiana/VALIDATION.md) |
| Maine | 1,174 / 1,174 | 597,159 / 597,141 | 1,387,817 / 1,386,137 | [23_maine/VALIDATION.md](23_maine/VALIDATION.md) |
| Maryland | 4,038 / 4,038 | 2,362,928 / 2,362,938 | 6,206,011 / 6,169,757 | [24_maryland/VALIDATION.md](24_maryland/VALIDATION.md) |
| Massachusetts | 5,076 / 5,076 | 2,785,042 / 2,785,026 | 7,044,056 / 7,021,676 | [25_massachusetts/VALIDATION.md](25_massachusetts/VALIDATION.md) |
| Michigan | 8,137 / 8,137 | 4,076,369 / 4,076,359 | 10,077,761 / 10,026,844 | [26_michigan/VALIDATION.md](26_michigan/VALIDATION.md) |
| Minnesota | 4,628 / 4,628 | 2,307,955 / 2,307,955 | 5,739,445 / 5,716,559 | [27_minnesota/VALIDATION.md](27_minnesota/VALIDATION.md) |
| Mississippi | 2,439 / 2,439 | 1,145,431 / 1,145,431 | 2,946,779 / 2,917,499 | [28_mississippi/VALIDATION.md](28_mississippi/VALIDATION.md) |
| Missouri | 5,014 / 5,014 | 2,508,227 / 2,508,227 | 6,191,814 / 6,161,549 | [29_missouri/VALIDATION.md](29_missouri/VALIDATION.md) |
| Montana | 899 / 899 | 458,859 / 458,859 | 1,116,875 / 1,109,905 | [30_montana/VALIDATION.md](30_montana/VALIDATION.md) |
| Nebraska | 1,648 / 1,648 | 797,847 / 797,847 | 1,978,707 / 1,974,101 | [31_nebraska/VALIDATION.md](31_nebraska/VALIDATION.md) |
| Nevada | 1,947 / 1,947 | 1,202,593 / 1,202,595 | 3,184,612 / 3,164,635 | [32_nevada/VALIDATION.md](32_nevada/VALIDATION.md) |
| New Hampshire | 994 / 994 | 555,822 / 555,822 | 1,394,868 / 1,388,287 | [33_new_hampshire/VALIDATION.md](33_new_hampshire/VALIDATION.md) |
| New Jersey | 6,528 / 6,528 | 3,507,701 / 3,507,699 | 9,343,809 / 9,289,934 | [34_new_jersey/VALIDATION.md](34_new_jersey/VALIDATION.md) |
| New Mexico | 1,600 / 1,600 | 837,414 / 837,414 | 2,120,246 / 2,087,049 | [35_new_mexico/VALIDATION.md](35_new_mexico/VALIDATION.md) |
| New York | 15,583 / 15,583 | 7,704,486 / 7,704,484 | 19,776,997 / 19,606,411 | [36_new_york/VALIDATION.md](36_new_york/VALIDATION.md) |
| North Carolina | 7,070 / 7,070 | 4,282,345 / 4,282,344 | 10,730,404 / 10,669,775 | [37_north_carolina/VALIDATION.md](37_north_carolina/VALIDATION.md) |
| North Dakota | 627 / 627 | 331,063 / 331,063 | 784,841 / 782,155 | [38_north_dakota/VALIDATION.md](38_north_dakota/VALIDATION.md) |
| Ohio | 9,418 / 9,418 | 4,863,191 / 4,863,192 | 11,810,293 / 11,756,943 | [39_ohio/VALIDATION.md](39_ohio/VALIDATION.md) |
| Oklahoma | 3,313 / 3,313 | 1,562,389 / 1,562,389 | 4,028,634 / 4,014,520 | [40_oklahoma/VALIDATION.md](40_oklahoma/VALIDATION.md) |
| Oregon | 2,954 / 2,954 | 1,718,422 / 1,718,423 | 4,254,293 / 4,242,601 | [41_oregon/VALIDATION.md](41_oregon/VALIDATION.md) |
| Pennsylvania | 10,037 / 10,037 | 5,274,853 / 5,274,850 | 13,018,639 / 12,946,249 | [42_pennsylvania/VALIDATION.md](42_pennsylvania/VALIDATION.md) |
| Rhode Island | 785 / 785 | 441,570 / 441,570 | 1,101,801 / 1,095,177 | [44_rhode_island/VALIDATION.md](44_rhode_island/VALIDATION.md) |
| South Carolina | 3,387 / 3,387 | 2,117,989 / 2,117,989 | 5,296,225 / 5,261,314 | [45_south_carolina/VALIDATION.md](45_south_carolina/VALIDATION.md) |
| South Dakota | 694 / 694 | 365,544 / 365,544 | 907,428 / 903,757 | [46_south_dakota/VALIDATION.md](46_south_dakota/VALIDATION.md) |
| Tennessee | 4,539 / 4,539 | 2,824,277 / 2,824,277 | 7,066,383 / 7,034,308 | [47_tennessee/VALIDATION.md](47_tennessee/VALIDATION.md) |
| Texas | 18,505 / 18,505 | 10,992,816 / 10,992,822 | 30,188,424 / 29,986,460 | [48_texas/VALIDATION.md](48_texas/VALIDATION.md) |
| Utah | 2,007 / 2,007 | 1,124,822 / 1,124,820 | 3,392,331 / 3,381,265 | [49_utah/VALIDATION.md](49_utah/VALIDATION.md) |
| Vermont | 545 / 545 | 273,416 / 273,416 | 647,106 / 645,858 | [50_vermont/VALIDATION.md](50_vermont/VALIDATION.md) |
| Virginia | 5,917 / 5,917 | 3,365,732 / 3,365,732 | 8,705,170 / 8,662,684 | [51_virginia/VALIDATION.md](51_virginia/VALIDATION.md) |
| Washington | 5,293 / 5,293 | 3,064,820 / 3,064,819 | 7,816,116 / 7,795,008 | [53_washington/VALIDATION.md](53_washington/VALIDATION.md) |
| West Virginia | 1,638 / 1,638 | 728,655 / 728,655 | 1,778,373 / 1,766,461 | [54_west_virginia/VALIDATION.md](54_west_virginia/VALIDATION.md) |
| Wisconsin | 4,671 / 4,671 | 2,479,480 / 2,479,476 | 5,914,872 / 5,896,681 | [55_wisconsin/VALIDATION.md](55_wisconsin/VALIDATION.md) |
| Wyoming | 456 / 456 | 243,318 / 243,318 | 582,397 / 581,914 | [56_wyoming/VALIDATION.md](56_wyoming/VALIDATION.md) |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
