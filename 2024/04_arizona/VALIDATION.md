<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Arizona: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_04_arizona.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 4,733 | 4,733 |
| Households | 2,856,081 | 2,856,080 |
| Population | 7,378,838 | 7,350,105 |

46 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Apache County | 22,610 | 64,397 | [04001_apache.md](04001_apache.md) |
| Cochise County | 56,777 | 124,695 | [04003_cochise.md](04003_cochise.md) |
| Coconino County | 68,256 | 145,117 | [04005_coconino.md](04005_coconino.md) |
| Gila County | 24,724 | 53,571 | [04007_gila.md](04007_gila.md) |
| Graham County | 15,552 | 39,228 | [04009_graham.md](04009_graham.md) |
| Greenlee County | 3,652 | 9,378 | [04011_greenlee.md](04011_greenlee.md) |
| La Paz County | 9,078 | 17,178 | [04012_la_paz.md](04012_la_paz.md) |
| Maricopa County | 1,802,942 | 4,539,727 | [04013_maricopa.md](04013_maricopa.md) |
| Mohave County | 106,115 | 220,471 | [04015_mohave.md](04015_mohave.md) |
| Navajo County | 42,805 | 108,148 | [04017_navajo.md](04017_navajo.md) |
| Pima County | 467,156 | 1,057,780 | [04019_pima.md](04019_pima.md) |
| Pinal County | 178,040 | 464,421 | [04021_pinal.md](04021_pinal.md) |
| Santa Cruz County | 17,105 | 48,259 | [04023_santa_cruz.md](04023_santa_cruz.md) |
| Yavapai County | 115,577 | 245,445 | [04025_yavapai.md](04025_yavapai.md) |
| Yuma County | 87,114 | 212,290 | [04027_yuma.md](04027_yuma.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 2,856,081 | 2,856,080 | -1 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 3,017,503 | 3,017,503 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 86,348 | 86,347 | -1 (-0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 32,339 | 32,341 | +2 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 42,735 | 42,735 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 219,915 | 218,821 | -1,094 (-0.5%) | 96.1% | -1 to +1 |
| $15,000 to $29,999 | 258,069 | 257,019 | -1,050 (-0.4%) | 96.7% | -2 to +1 |
| $30,000 to $44,999 | 292,767 | 292,296 | -471 (-0.2%) | 96.0% | -1 to +2 |
| $45,000 to $59,999 | 299,146 | 299,276 | +130 (+0.0%) | 96.3% | -1 to +2 |
| $60,000 to $74,999 | 274,886 | 275,261 | +375 (+0.1%) | 96.9% | -1 to +2 |
| $75,000 to $99,999 | 385,994 | 387,323 | +1,329 (+0.3%) | 95.3% | -1 to +3 |
| $100,000 to $124,999 | 308,860 | 309,380 | +520 (+0.2%) | 96.4% | -1 to +2 |
| $125,000 to $149,999 | 216,619 | 216,531 | -88 (-0.0%) | 97.5% | -1 to +1 |
| $150,000 to $199,999 | 269,589 | 269,933 | +344 (+0.1%) | 97.3% | -1 to +2 |
| $200,000 or more | 330,236 | 330,240 | +4 (+0.0%) | 97.1% | -1 to +2 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 786,211 | 783,949 | -2,262 (-0.3%) | 76.3% | -15 to +13 |
| 2 people | 1,017,324 | 1,018,178 | +854 (+0.1%) | 85.1% | -7 to +9 |
| 3 people | 408,621 | 407,772 | -849 (-0.2%) | 90.6% | -6 to +5 |
| 4 or more people | 643,925 | 646,181 | +2,256 (+0.4%) | 79.2% | -11 to +14 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 820,269 | 819,358 | -911 (-0.1%) | 96.3% | -2 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 153,437 | 148,188 | -5,249 (-3.4%) | 91.8% | -8 to +3 |
| 1 vehicle | 982,821 | 983,015 | +194 (+0.0%) | 79.3% | -13 to +15 |
| 2 vehicles | 1,074,985 | 1,081,673 | +6,688 (+0.6%) | 79.3% | -10 to +20 |
| 3 vehicles | 424,469 | 424,298 | -171 (-0.0%) | 84.4% | -8 to +10 |
| 4 or more vehicles | 220,369 | 218,906 | -1,463 (-0.7%) | 86.9% | -8 to +7 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 1,924,098 | 1,920,511 | -3,587 (-0.2%) | 83.5% | -16 to +7 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 7,378,838 | 7,350,105 | -28,733 (-0.4%) | 76.1% | -43 to +15 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 833,597 | 828,233 | -5,364 (-0.6%) | 92.2% | -10 to +6 |
| 10 to 19 | 957,633 | 955,783 | -1,850 (-0.2%) | 91.9% | -9 to +8 |
| 20 to 24 | 498,933 | 495,611 | -3,322 (-0.7%) | 95.6% | -5 to +4 |
| 25 to 29 | 508,668 | 505,203 | -3,465 (-0.7%) | 95.6% | -6 to +3 |
| 30 to 39 | 984,707 | 979,368 | -5,339 (-0.5%) | 93.2% | -9 to +5 |
| 40 to 49 | 883,232 | 880,274 | -2,958 (-0.3%) | 94.0% | -8 to +4 |
| 50 to 59 | 858,822 | 855,999 | -2,823 (-0.3%) | 95.1% | -7 to +4 |
| 60 to 69 | 878,910 | 877,813 | -1,097 (-0.1%) | 95.7% | -5 to +5 |
| 70 to 79 | 658,139 | 657,060 | -1,079 (-0.2%) | 97.0% | -4 to +3 |
| 80 and over | 316,197 | 314,761 | -1,436 (-0.5%) | 98.5% | -2 to +2 |
| 18 and over | 5,784,462 | 5,763,514 | -20,948 (-0.4%) | 73.5% | -40 to +17 |
| 21 and over | 5,488,881 | 5,467,766 | -21,115 (-0.4%) | 75.3% | -35 to +16 |
| 62 and over | 1,668,181 | 1,663,833 | -4,348 (-0.3%) | 93.4% | -9 to +4 |
| 67 and over | 1,226,093 | 1,223,561 | -2,532 (-0.2%) | 95.9% | -6 to +4 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 3,683,473 | 3,667,670 | -15,803 (-0.4%) | 84.2% | -27 to +11 |
| Female | 3,695,365 | 3,682,435 | -12,930 (-0.3%) | 83.8% | -24 to +12 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 474,285 | 471,761 | -2,524 (-0.5%) | 96.7% | -3 to +3 |
| Hispanic, Black | 17,242 | 15,007 | -2,235 (-13.0%) | 98.9% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 56,944 | 53,417 | -3,527 (-6.2%) | 98.4% | +0 to +0 |
| Hispanic, Asian | 7,858 | 6,678 | -1,180 (-15.0%) | 99.3% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 1,887 | 915 | -972 (-51.5%) | 99.5% | +0 to +0 |
| Hispanic, Other race | 636,913 | 633,783 | -3,130 (-0.5%) | 95.1% | -4 to +4 |
| Hispanic, Two or more races | 1,118,677 | 1,115,563 | -3,114 (-0.3%) | 93.1% | -7 to +5 |
| Not Hispanic, White | 3,879,594 | 3,889,325 | +9,731 (+0.3%) | 83.9% | -12 to +24 |
| Not Hispanic, Black | 322,321 | 318,096 | -4,225 (-1.3%) | 97.4% | -2 to +1 |
| Not Hispanic, American Indian and Alaska Native | 237,195 | 228,537 | -8,658 (-3.7%) | 97.3% | -1 to +1 |
| Not Hispanic, Asian | 256,161 | 254,421 | -1,740 (-0.7%) | 98.3% | -1 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 12,507 | 9,883 | -2,624 (-21.0%) | 98.7% | +0 to +0 |
| Not Hispanic, Other race | 33,946 | 31,743 | -2,203 (-6.5%) | 99.0% | +0 to +0 |
| Not Hispanic, Two or more races | 323,308 | 320,976 | -2,332 (-0.7%) | 97.4% | -2 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 3,379,754 | 3,371,238 | -8,516 (-0.3%) | 89.4% | -17 to +5 |
| Workers 16 to 64 | 3,171,797 | 3,163,905 | -7,892 (-0.2%) | 89.7% | -17 to +6 |
| Workers 65 and over | 207,957 | 207,333 | -624 (-0.3%) | 99.1% | -1 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 2,598,658 | 2,595,709 | -2,949 (-0.1%) | 80.1% | -21 to +25 |
| Public transit | 35,482 | 32,097 | -3,385 (-9.5%) | 97.4% | -2 to +1 |
| Bicycle | 16,691 | 14,682 | -2,009 (-12.0%) | 98.6% | -1 to +0 |
| Walked | 55,804 | 51,863 | -3,941 (-7.1%) | 96.9% | -3 to +1 |
| Worked from home | 620,550 | 617,123 | -3,427 (-0.6%) | 90.3% | -11 to +9 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 5,184,054 | 5,177,164 | -6,890 (-0.1%) | 66.2% | -51 to +45 |
| Spanish | 1,344,168 | 1,329,552 | -14,616 (-1.1%) | 81.5% | -37 to +22 |
| French, Haitian, Cajun | 20,323 | 17,930 | -2,393 (-11.8%) | 98.7% | +0 to +0 |
| West Germanic | 20,822 | 18,924 | -1,898 (-9.1%) | 98.8% | -1 to +0 |
| Korean | 12,765 | 11,356 | -1,409 (-11.0%) | 99.1% | +0 to +0 |
| Chinese | 35,144 | 32,812 | -2,332 (-6.6%) | 98.5% | -1 to +0 |
| Tagalog | 28,867 | 26,749 | -2,118 (-7.3%) | 98.2% | -1 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 2,881,611 | 2,881,091 | -520 (-0.0%) | 75.3% | -36 to +34 |
| Widowed | 328,935 | 324,632 | -4,303 (-1.3%) | 92.9% | -10 to +5 |
| Divorced or separated | 792,753 | 784,934 | -7,819 (-1.0%) | 85.9% | -22 to +12 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 2,379,877 | 2,376,653 | -3,224 (-0.1%) | 76.3% | -30 to +33 |
| Associate's degree | 471,723 | 466,500 | -5,223 (-1.1%) | 90.7% | -13 to +8 |
| Bachelor's degree | 1,035,236 | 1,030,743 | -4,493 (-0.4%) | 86.7% | -16 to +13 |
| Graduate or professional degree | 582,543 | 577,143 | -5,400 (-0.9%) | 91.8% | -11 to +6 |
| Doctorate | 78,561 | 76,861 | -1,700 (-2.2%) | 98.4% | -2 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 76,146 | 70,927 | -5,219 (-6.9%) | 95.4% | -7 to +2 |
| College undergraduate | 361,508 | 356,291 | -5,217 (-1.4%) | 90.9% | -12 to +8 |
| Graduate or professional school | 95,862 | 91,303 | -4,559 (-4.8%) | 96.0% | -6 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
