<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# New Hampshire: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_33_new_hampshire.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 994 | 994 |
| Households | 555,822 | 555,822 |
| Population | 1,394,868 | 1,388,287 |

6 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Belknap County | 27,471 | 64,364 | [33001_belknap.md](33001_belknap.md) |
| Carroll County | 22,523 | 50,714 | [33003_carroll.md](33003_carroll.md) |
| Cheshire County | 34,436 | 77,061 | [33005_cheshire.md](33005_cheshire.md) |
| Coos County | 16,147 | 31,346 | [33007_coos.md](33007_coos.md) |
| Grafton County | 44,302 | 91,687 | [33009_grafton.md](33009_grafton.md) |
| Hillsborough County | 177,144 | 424,558 | [33011_hillsborough.md](33011_hillsborough.md) |
| Merrimack County | 67,073 | 155,795 | [33013_merrimack.md](33013_merrimack.md) |
| Rockingham County | 130,076 | 318,683 | [33015_rockingham.md](33015_rockingham.md) |
| Strafford County | 60,326 | 131,986 | [33017_strafford.md](33017_strafford.md) |
| Sullivan County | 17,357 | 42,093 | [33019_sullivan.md](33019_sullivan.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 555,822 | 555,822 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 596,855 | 596,855 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 15,106 | 15,106 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 5,255 | 5,255 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 20,672 | 20,672 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 30,371 | 30,300 | -71 (-0.2%) | 97.5% | -1 to +0 |
| $15,000 to $29,999 | 41,498 | 41,247 | -251 (-0.6%) | 98.1% | -1 to +0 |
| $30,000 to $44,999 | 45,722 | 45,627 | -95 (-0.2%) | 98.6% | -1 to +0 |
| $45,000 to $59,999 | 46,957 | 46,754 | -203 (-0.4%) | 98.2% | -1 to +1 |
| $60,000 to $74,999 | 47,049 | 46,933 | -116 (-0.2%) | 98.8% | -1 to +1 |
| $75,000 to $99,999 | 68,837 | 69,243 | +406 (+0.6%) | 97.3% | +0 to +1 |
| $100,000 to $124,999 | 62,458 | 62,403 | -55 (-0.1%) | 97.8% | +0 to +1 |
| $125,000 to $149,999 | 48,682 | 48,717 | +35 (+0.1%) | 98.5% | +0 to +1 |
| $150,000 to $199,999 | 70,817 | 70,962 | +145 (+0.2%) | 98.2% | +0 to +1 |
| $200,000 or more | 93,431 | 93,636 | +205 (+0.2%) | 97.4% | +0 to +2 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 152,350 | 150,037 | -2,313 (-1.5%) | 77.2% | -20 to +7 |
| 2 people | 213,465 | 213,534 | +69 (+0.0%) | 89.3% | -6 to +6 |
| 3 people | 85,443 | 86,222 | +779 (+0.9%) | 90.9% | -3 to +7 |
| 4 or more people | 104,564 | 106,029 | +1,465 (+1.4%) | 82.4% | -5 to +14 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 144,359 | 144,386 | +27 (+0.0%) | 98.3% | -1 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 25,527 | 24,619 | -908 (-3.6%) | 93.4% | -6 to +1 |
| 1 vehicle | 173,255 | 172,390 | -865 (-0.5%) | 84.0% | -13 to +6 |
| 2 vehicles | 226,897 | 227,522 | +625 (+0.3%) | 86.6% | -6 to +10 |
| 3 vehicles | 87,384 | 87,903 | +519 (+0.6%) | 89.4% | -3 to +7 |
| 4 or more vehicles | 42,759 | 43,388 | +629 (+1.5%) | 91.9% | -1 to +7 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 404,453 | 403,932 | -521 (-0.1%) | 87.6% | -8 to +5 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 1,394,868 | 1,388,287 | -6,581 (-0.5%) | 79.9% | -41 to +9 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 130,141 | 129,906 | -235 (-0.2%) | 95.6% | -4 to +4 |
| 10 to 19 | 161,320 | 160,617 | -703 (-0.4%) | 94.5% | -4 to +5 |
| 20 to 24 | 84,178 | 83,334 | -844 (-1.0%) | 97.0% | -3 to +1 |
| 25 to 29 | 85,123 | 84,646 | -477 (-0.6%) | 97.9% | -4 to +1 |
| 30 to 39 | 179,860 | 178,736 | -1,124 (-0.6%) | 95.0% | -7 to +2 |
| 40 to 49 | 163,634 | 162,613 | -1,021 (-0.6%) | 96.5% | -6 to +2 |
| 50 to 59 | 197,798 | 196,988 | -810 (-0.4%) | 95.8% | -7 to +2 |
| 60 to 69 | 206,270 | 205,545 | -725 (-0.4%) | 96.5% | -6 to +2 |
| 70 to 79 | 126,922 | 126,488 | -434 (-0.3%) | 98.2% | -4 to +1 |
| 80 and over | 59,622 | 59,414 | -208 (-0.3%) | 99.4% | -2 to +1 |
| 18 and over | 1,140,388 | 1,133,509 | -6,879 (-0.6%) | 76.3% | -45 to +10 |
| 21 and over | 1,085,348 | 1,079,684 | -5,664 (-0.5%) | 76.8% | -33 to +12 |
| 62 and over | 347,878 | 346,887 | -991 (-0.3%) | 95.1% | -8 to +2 |
| 67 and over | 240,443 | 239,631 | -812 (-0.3%) | 97.4% | -5 to +1 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 696,497 | 693,476 | -3,021 (-0.4%) | 88.6% | -20 to +6 |
| Female | 698,371 | 694,811 | -3,560 (-0.5%) | 88.0% | -23 to +6 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 13,873 | 13,394 | -479 (-3.5%) | 98.3% | +0 to +1 |
| Hispanic, Black | 1,634 | 1,334 | -300 (-18.4%) | 98.9% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 1,009 | 696 | -313 (-31.0%) | 99.2% | +0 to +0 |
| Hispanic, Asian | 134 | 52 | -82 (-61.2%) | 99.7% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 45 | 18 | -27 (-60.0%) | 99.9% | +0 to +0 |
| Hispanic, Other race | 14,100 | 12,982 | -1,118 (-7.9%) | 97.7% | -1 to +0 |
| Hispanic, Two or more races | 34,588 | 33,801 | -787 (-2.3%) | 97.8% | -1 to +1 |
| Not Hispanic, White | 1,212,424 | 1,211,140 | -1,284 (-0.1%) | 79.8% | -28 to +21 |
| Not Hispanic, Black | 18,704 | 18,063 | -641 (-3.4%) | 98.4% | -0 to +1 |
| Not Hispanic, American Indian and Alaska Native | 951 | 837 | -114 (-12.0%) | 99.6% | +0 to +0 |
| Not Hispanic, Asian | 35,738 | 35,271 | -467 (-1.3%) | 98.4% | -1 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 276 | 179 | -97 (-35.1%) | 99.7% | +0 to +0 |
| Not Hispanic, Other race | 6,089 | 5,431 | -658 (-10.8%) | 99.1% | +0 to +0 |
| Not Hispanic, Two or more races | 55,303 | 55,089 | -214 (-0.4%) | 98.6% | -2 to +1 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 734,959 | 733,423 | -1,536 (-0.2%) | 93.2% | -11 to +2 |
| Workers 16 to 64 | 674,111 | 672,555 | -1,556 (-0.2%) | 92.9% | -11 to +3 |
| Workers 65 and over | 60,848 | 60,868 | +20 (+0.0%) | 99.7% | -1 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 581,338 | 580,145 | -1,193 (-0.2%) | 86.8% | -15 to +15 |
| Public transit | 3,946 | 3,354 | -592 (-15.0%) | 98.0% | -1 to +0 |
| Bicycle | 1,492 | 1,148 | -344 (-23.1%) | 99.1% | +0 to +0 |
| Walked | 16,551 | 15,665 | -886 (-5.4%) | 97.2% | -4 to +1 |
| Worked from home | 123,687 | 123,167 | -520 (-0.4%) | 93.6% | -8 to +6 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 1,226,265 | 1,222,991 | -3,274 (-0.3%) | 68.2% | -45 to +27 |
| Spanish | 34,831 | 32,318 | -2,513 (-7.2%) | 94.5% | -5 to +2 |
| French, Haitian, Cajun | 16,022 | 15,389 | -633 (-4.0%) | 98.3% | -2 to +1 |
| West Germanic | 4,339 | 4,176 | -163 (-3.8%) | 99.4% | +0 to +0 |
| Korean | 1,737 | 1,295 | -442 (-25.4%) | 98.8% | +0 to +0 |
| Chinese | 5,018 | 3,993 | -1,025 (-20.4%) | 98.3% | -1 to +0 |
| Tagalog | 1,883 | 1,130 | -753 (-40.0%) | 98.1% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 604,355 | 604,882 | +527 (+0.1%) | 81.9% | -23 to +26 |
| Widowed | 66,336 | 65,244 | -1,092 (-1.6%) | 95.4% | -7 to +2 |
| Divorced or separated | 155,556 | 153,086 | -2,470 (-1.6%) | 90.9% | -13 to +5 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 447,593 | 446,090 | -1,503 (-0.3%) | 83.6% | -20 to +17 |
| Associate's degree | 100,347 | 99,195 | -1,152 (-1.1%) | 93.8% | -9 to +5 |
| Bachelor's degree | 249,695 | 248,616 | -1,079 (-0.4%) | 88.6% | -12 to +11 |
| Graduate or professional degree | 146,236 | 145,053 | -1,183 (-0.8%) | 92.9% | -10 to +6 |
| Doctorate | 18,345 | 17,715 | -630 (-3.4%) | 97.9% | -3 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 17,190 | 16,298 | -892 (-5.2%) | 97.2% | -7 to +1 |
| College undergraduate | 65,303 | 63,207 | -2,096 (-3.2%) | 93.6% | -7 to +4 |
| Graduate or professional school | 17,933 | 17,523 | -410 (-2.3%) | 98.0% | -2 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
