<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Maryland: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_24_maryland.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 4,038 | 4,038 |
| Households | 2,362,928 | 2,362,938 |
| Population | 6,206,011 | 6,169,757 |

35 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Allegany County | 33,905 | 67,447 | [24001_allegany.md](24001_allegany.md) |
| Anne Arundel County | 238,000 | 595,577 | [24003_anne_arundel.md](24003_anne_arundel.md) |
| Baltimore County | 352,363 | 844,521 | [24005_baltimore.md](24005_baltimore.md) |
| Calvert County | 34,002 | 94,338 | [24009_calvert.md](24009_calvert.md) |
| Caroline County | 13,076 | 33,473 | [24011_caroline.md](24011_caroline.md) |
| Carroll County | 68,386 | 175,363 | [24013_carroll.md](24013_carroll.md) |
| Cecil County | 42,307 | 104,823 | [24015_cecil.md](24015_cecil.md) |
| Charles County | 62,298 | 170,082 | [24017_charles.md](24017_charles.md) |
| Dorchester County | 14,023 | 32,277 | [24019_dorchester.md](24019_dorchester.md) |
| Frederick County | 109,351 | 286,762 | [24021_frederick.md](24021_frederick.md) |
| Garrett County | 13,268 | 28,725 | [24023_garrett.md](24023_garrett.md) |
| Harford County | 103,612 | 263,239 | [24025_harford.md](24025_harford.md) |
| Howard County | 123,810 | 336,009 | [24027_howard.md](24027_howard.md) |
| Kent County | 10,085 | 19,424 | [24029_kent.md](24029_kent.md) |
| Montgomery County | 397,834 | 1,060,707 | [24031_montgomery.md](24031_montgomery.md) |
| Prince George's County | 366,963 | 952,820 | [24033_prince_george_s.md](24033_prince_george_s.md) |
| Queen Anne's County | 20,288 | 51,781 | [24035_queen_anne_s.md](24035_queen_anne_s.md) |
| St. Mary's County | 45,110 | 115,108 | [24037_st_mary_s.md](24037_st_mary_s.md) |
| Somerset County | 13,320 | 24,433 | [24039_somerset.md](24039_somerset.md) |
| Talbot County | 16,878 | 37,692 | [24041_talbot.md](24041_talbot.md) |
| Washington County | 67,238 | 155,405 | [24043_washington.md](24043_washington.md) |
| Wicomico County | 44,589 | 104,401 | [24045_wicomico.md](24045_wicomico.md) |
| Worcester County | 24,876 | 53,929 | [24047_worcester.md](24047_worcester.md) |
| Baltimore city | 276,547 | 561,421 | [24510_baltimore_city.md](24510_baltimore_city.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 2,362,928 | 2,362,938 | +10 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 2,492,129 | 2,492,129 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 59,916 | 59,908 | -8 (-0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 23,663 | 23,660 | -3 (-0.0%) | 100.0% | +0 to +0 |
| College housing | 45,622 | 45,623 | +1 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 162,021 | 160,975 | -1,046 (-0.6%) | 96.3% | -2 to +1 |
| $15,000 to $29,999 | 157,983 | 157,035 | -948 (-0.6%) | 96.8% | -2 to +1 |
| $30,000 to $44,999 | 175,770 | 175,505 | -265 (-0.2%) | 96.6% | -1 to +1 |
| $45,000 to $59,999 | 182,548 | 182,508 | -40 (-0.0%) | 96.4% | -1 to +2 |
| $60,000 to $74,999 | 181,955 | 181,842 | -113 (-0.1%) | 97.1% | -1 to +1 |
| $75,000 to $99,999 | 281,948 | 282,023 | +75 (+0.0%) | 96.1% | -1 to +2 |
| $100,000 to $124,999 | 250,350 | 250,936 | +586 (+0.2%) | 96.6% | -1 to +2 |
| $125,000 to $149,999 | 195,428 | 195,176 | -252 (-0.1%) | 97.4% | -1 to +1 |
| $150,000 to $199,999 | 295,150 | 295,533 | +383 (+0.1%) | 96.7% | -1 to +2 |
| $200,000 or more | 479,775 | 481,405 | +1,630 (+0.3%) | 95.9% | -1 to +3 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 677,124 | 670,954 | -6,170 (-0.9%) | 73.9% | -17 to +11 |
| 2 people | 757,717 | 756,284 | -1,433 (-0.2%) | 86.3% | -7 to +6 |
| 3 people | 379,100 | 379,062 | -38 (-0.0%) | 90.3% | -5 to +6 |
| 4 or more people | 548,987 | 556,638 | +7,651 (+1.4%) | 76.3% | -8 to +19 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 723,732 | 723,541 | -191 (-0.0%) | 96.0% | -2 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 207,618 | 203,503 | -4,115 (-2.0%) | 86.6% | -12 to +6 |
| 1 vehicle | 791,417 | 792,870 | +1,453 (+0.2%) | 77.3% | -15 to +18 |
| 2 vehicles | 846,669 | 850,420 | +3,751 (+0.4%) | 78.6% | -11 to +18 |
| 3 vehicles | 344,643 | 344,985 | +342 (+0.1%) | 85.6% | -8 to +9 |
| 4 or more vehicles | 172,581 | 171,160 | -1,421 (-0.8%) | 89.8% | -6 to +5 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 1,597,565 | 1,591,480 | -6,085 (-0.4%) | 82.2% | -19 to +6 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 6,206,011 | 6,169,757 | -36,254 (-0.6%) | 73.6% | -55 to +9 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 736,121 | 725,753 | -10,368 (-1.4%) | 89.7% | -19 to +5 |
| 10 to 19 | 795,641 | 789,753 | -5,888 (-0.7%) | 90.9% | -14 to +6 |
| 20 to 24 | 372,914 | 370,501 | -2,413 (-0.6%) | 96.0% | -4 to +3 |
| 25 to 29 | 388,826 | 386,274 | -2,552 (-0.7%) | 95.9% | -5 to +3 |
| 30 to 39 | 861,841 | 858,760 | -3,081 (-0.4%) | 93.0% | -9 to +6 |
| 40 to 49 | 786,302 | 783,787 | -2,515 (-0.3%) | 94.4% | -7 to +5 |
| 50 to 59 | 818,009 | 813,956 | -4,053 (-0.5%) | 94.4% | -9 to +4 |
| 60 to 69 | 751,283 | 749,054 | -2,229 (-0.3%) | 95.9% | -7 to +3 |
| 70 to 79 | 459,872 | 458,599 | -1,273 (-0.3%) | 97.9% | -4 to +2 |
| 80 and over | 235,202 | 233,320 | -1,882 (-0.8%) | 98.5% | -3 to +1 |
| 18 and over | 4,829,511 | 4,810,476 | -19,035 (-0.4%) | 74.4% | -39 to +13 |
| 21 and over | 4,600,774 | 4,580,060 | -20,714 (-0.5%) | 74.8% | -37 to +13 |
| 62 and over | 1,277,104 | 1,272,680 | -4,424 (-0.3%) | 93.9% | -9 to +4 |
| 67 and over | 890,671 | 888,093 | -2,578 (-0.3%) | 96.4% | -7 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 3,019,876 | 3,001,545 | -18,331 (-0.6%) | 83.4% | -31 to +7 |
| Female | 3,186,135 | 3,168,212 | -17,923 (-0.6%) | 82.4% | -30 to +8 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 97,948 | 94,128 | -3,820 (-3.9%) | 97.6% | -1 to +1 |
| Hispanic, Black | 25,699 | 20,824 | -4,875 (-19.0%) | 97.9% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 18,793 | 15,043 | -3,750 (-20.0%) | 98.2% | +0 to +0 |
| Hispanic, Asian | 2,550 | 1,424 | -1,126 (-44.2%) | 99.4% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 634 | 169 | -465 (-73.3%) | 99.8% | +0 to +0 |
| Hispanic, Other race | 388,310 | 379,992 | -8,318 (-2.1%) | 95.0% | -6 to +2 |
| Hispanic, Two or more races | 241,012 | 236,321 | -4,691 (-1.9%) | 96.9% | -4 to +1 |
| Not Hispanic, White | 2,890,956 | 2,897,372 | +6,416 (+0.2%) | 87.4% | -10 to +18 |
| Not Hispanic, Black | 1,796,433 | 1,789,067 | -7,366 (-0.4%) | 85.6% | -21 to +14 |
| Not Hispanic, American Indian and Alaska Native | 6,943 | 6,131 | -812 (-11.7%) | 99.4% | +0 to +0 |
| Not Hispanic, Asian | 406,030 | 404,153 | -1,877 (-0.5%) | 97.2% | -2 to +2 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 2,074 | 1,109 | -965 (-46.5%) | 99.4% | +0 to +0 |
| Not Hispanic, Other race | 41,380 | 38,826 | -2,554 (-6.2%) | 98.6% | +0 to +0 |
| Not Hispanic, Two or more races | 287,249 | 285,198 | -2,051 (-0.7%) | 97.2% | -3 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 3,127,685 | 3,118,651 | -9,034 (-0.3%) | 88.2% | -20 to +6 |
| Workers 16 to 64 | 2,903,686 | 2,895,068 | -8,618 (-0.3%) | 87.9% | -19 to +7 |
| Workers 65 and over | 223,999 | 223,583 | -416 (-0.2%) | 99.5% | -1 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 2,268,107 | 2,268,451 | +344 (+0.0%) | 77.0% | -23 to +30 |
| Public transit | 131,271 | 127,997 | -3,274 (-2.5%) | 93.4% | -8 to +6 |
| Bicycle | 8,406 | 7,008 | -1,398 (-16.6%) | 98.8% | +0 to +0 |
| Walked | 63,417 | 57,456 | -5,961 (-9.4%) | 96.2% | -4 to +2 |
| Worked from home | 604,400 | 599,313 | -5,087 (-0.8%) | 88.8% | -13 to +10 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 4,617,626 | 4,611,987 | -5,639 (-0.1%) | 63.6% | -59 to +51 |
| Spanish | 562,050 | 554,084 | -7,966 (-1.4%) | 83.7% | -28 to +18 |
| French, Haitian, Cajun | 76,821 | 70,791 | -6,030 (-7.8%) | 96.8% | -4 to +1 |
| West Germanic | 19,793 | 17,581 | -2,212 (-11.2%) | 98.6% | -1 to +0 |
| Korean | 37,306 | 35,404 | -1,902 (-5.1%) | 98.5% | -1 to +0 |
| Chinese | 71,414 | 69,271 | -2,143 (-3.0%) | 97.7% | -2 to +1 |
| Tagalog | 35,197 | 32,349 | -2,848 (-8.1%) | 98.1% | -2 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 2,373,865 | 2,375,946 | +2,081 (+0.1%) | 76.0% | -32 to +36 |
| Widowed | 278,780 | 274,092 | -4,688 (-1.7%) | 93.1% | -11 to +5 |
| Divorced or separated | 581,617 | 574,623 | -6,994 (-1.2%) | 85.6% | -24 to +12 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 1,757,371 | 1,750,879 | -6,492 (-0.4%) | 76.1% | -35 to +27 |
| Associate's degree | 294,496 | 288,714 | -5,782 (-2.0%) | 91.6% | -13 to +6 |
| Bachelor's degree | 975,248 | 973,286 | -1,962 (-0.2%) | 83.2% | -18 to +17 |
| Graduate or professional degree | 765,076 | 761,339 | -3,737 (-0.5%) | 87.3% | -15 to +12 |
| Doctorate | 128,452 | 125,319 | -3,133 (-2.4%) | 96.5% | -5 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 86,900 | 80,429 | -6,471 (-7.4%) | 94.1% | -10 to +2 |
| College undergraduate | 313,155 | 306,135 | -7,020 (-2.2%) | 89.2% | -18 to +8 |
| Graduate or professional school | 116,230 | 112,008 | -4,222 (-3.6%) | 95.2% | -7 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
