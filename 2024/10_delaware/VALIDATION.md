<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Delaware: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_10_delaware.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 701 | 701 |
| Households | 402,038 | 402,038 |
| Population | 1,021,191 | 1,012,732 |

2 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Kent County | 75,812 | 187,259 | [10001_kent.md](10001_kent.md) |
| New Castle County | 240,369 | 571,459 | [10003_new_castle.md](10003_new_castle.md) |
| Sussex County | 109,150 | 254,014 | [10005_sussex.md](10005_sussex.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 402,038 | 402,038 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 425,331 | 425,331 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 9,544 | 9,544 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 1,861 | 1,861 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 11,888 | 11,888 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 27,138 | 26,858 | -280 (-1.0%) | 96.4% | -2 to +1 |
| $15,000 to $29,999 | 31,777 | 31,650 | -127 (-0.4%) | 96.7% | -3 to +1 |
| $30,000 to $44,999 | 41,034 | 40,765 | -269 (-0.7%) | 94.4% | -3 to +2 |
| $45,000 to $59,999 | 40,760 | 40,962 | +202 (+0.5%) | 94.4% | -2 to +4 |
| $60,000 to $74,999 | 36,907 | 36,876 | -31 (-0.1%) | 97.0% | -2 to +2 |
| $75,000 to $99,999 | 54,390 | 54,612 | +222 (+0.4%) | 95.4% | -1 to +4 |
| $100,000 to $124,999 | 43,603 | 43,836 | +233 (+0.5%) | 95.4% | -1 to +3 |
| $125,000 to $149,999 | 32,629 | 32,788 | +159 (+0.5%) | 97.0% | +0 to +3 |
| $150,000 to $199,999 | 43,811 | 43,533 | -278 (-0.6%) | 95.7% | -1 to +2 |
| $200,000 or more | 49,989 | 50,158 | +169 (+0.3%) | 95.6% | -1 to +3 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 114,643 | 113,039 | -1,604 (-1.4%) | 60.2% | -27 to +17 |
| 2 people | 144,244 | 144,321 | +77 (+0.1%) | 76.5% | -11 to +12 |
| 3 people | 61,769 | 61,822 | +53 (+0.1%) | 84.3% | -8 to +9 |
| 4 or more people | 81,382 | 82,856 | +1,474 (+1.8%) | 61.9% | -18 to +24 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 110,325 | 110,321 | -4 (-0.0%) | 93.4% | -3 to +3 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 24,967 | 23,600 | -1,367 (-5.5%) | 88.0% | -13 to +4 |
| 1 vehicle | 135,492 | 135,830 | +338 (+0.2%) | 72.2% | -23 to +23 |
| 2 vehicles | 155,609 | 156,531 | +922 (+0.6%) | 72.2% | -18 to +25 |
| 3 vehicles | 59,168 | 59,283 | +115 (+0.2%) | 77.6% | -11 to +14 |
| 4 or more vehicles | 26,802 | 26,794 | -8 (-0.0%) | 87.7% | -6 to +8 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 293,383 | 291,696 | -1,687 (-0.6%) | 75.5% | -25 to +10 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 1,021,191 | 1,012,732 | -8,459 (-0.8%) | 62.9% | -75 to +20 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 112,606 | 110,468 | -2,138 (-1.9%) | 86.7% | -26 to +10 |
| 10 to 19 | 125,825 | 124,723 | -1,102 (-0.9%) | 89.4% | -12 to +9 |
| 20 to 24 | 59,716 | 59,395 | -321 (-0.5%) | 94.7% | -4 to +5 |
| 25 to 29 | 61,281 | 60,299 | -982 (-1.6%) | 94.6% | -9 to +2 |
| 30 to 39 | 130,021 | 129,100 | -921 (-0.7%) | 90.6% | -14 to +6 |
| 40 to 49 | 117,223 | 117,010 | -213 (-0.2%) | 90.9% | -10 to +9 |
| 50 to 59 | 128,332 | 127,422 | -910 (-0.7%) | 91.9% | -12 to +5 |
| 60 to 69 | 147,189 | 145,961 | -1,228 (-0.8%) | 94.0% | -10 to +5 |
| 70 to 79 | 94,661 | 94,329 | -332 (-0.4%) | 96.9% | -5 to +3 |
| 80 and over | 44,337 | 44,025 | -312 (-0.7%) | 98.4% | -3 to +1 |
| 18 and over | 809,519 | 804,717 | -4,802 (-0.6%) | 63.3% | -60 to +24 |
| 21 and over | 769,414 | 764,217 | -5,197 (-0.7%) | 63.6% | -52 to +26 |
| 62 and over | 255,747 | 254,029 | -1,718 (-0.7%) | 90.4% | -16 to +6 |
| 67 and over | 180,962 | 180,403 | -559 (-0.3%) | 93.6% | -10 to +5 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 494,652 | 489,989 | -4,663 (-0.9%) | 75.3% | -39 to +15 |
| Female | 526,539 | 522,743 | -3,796 (-0.7%) | 74.0% | -40 to +15 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 18,329 | 17,089 | -1,240 (-6.8%) | 97.3% | -3 to +1 |
| Hispanic, Black | 5,561 | 4,836 | -725 (-13.0%) | 98.3% | -1 to +0 |
| Hispanic, American Indian and Alaska Native | 2,775 | 1,918 | -857 (-30.9%) | 98.9% | +0 to +0 |
| Hispanic, Asian | 109 | 49 | -60 (-55.0%) | 99.9% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 141 | 10 | -131 (-92.9%) | 99.6% | +0 to +0 |
| Hispanic, Other race | 42,081 | 40,556 | -1,525 (-3.6%) | 95.3% | -8 to +2 |
| Hispanic, Two or more races | 43,839 | 43,013 | -826 (-1.9%) | 95.7% | -7 to +1 |
| Not Hispanic, White | 593,492 | 594,462 | +970 (+0.2%) | 74.2% | -23 to +29 |
| Not Hispanic, Black | 218,269 | 216,223 | -2,046 (-0.9%) | 86.9% | -25 to +9 |
| Not Hispanic, American Indian and Alaska Native | 1,237 | 1,158 | -79 (-6.4%) | 99.6% | +0 to +0 |
| Not Hispanic, Asian | 43,639 | 43,097 | -542 (-1.2%) | 97.0% | -3 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 217 | 157 | -60 (-27.6%) | 99.6% | +0 to +0 |
| Not Hispanic, Other race | 5,164 | 4,301 | -863 (-16.7%) | 98.4% | -1 to +0 |
| Not Hispanic, Two or more races | 46,338 | 45,863 | -475 (-1.0%) | 96.9% | -5 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 481,641 | 479,676 | -1,965 (-0.4%) | 84.7% | -27 to +9 |
| Workers 16 to 64 | 445,585 | 443,787 | -1,798 (-0.4%) | 85.0% | -28 to +9 |
| Workers 65 and over | 36,056 | 35,889 | -167 (-0.5%) | 99.3% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 383,164 | 383,534 | +370 (+0.1%) | 71.5% | -30 to +34 |
| Public transit | 8,843 | 7,864 | -979 (-11.1%) | 93.3% | -11 to +4 |
| Bicycle | 1,531 | 1,103 | -428 (-28.0%) | 98.4% | +0 to +0 |
| Walked | 9,565 | 8,750 | -815 (-8.5%) | 95.7% | -7 to +2 |
| Worked from home | 72,454 | 71,693 | -761 (-1.1%) | 85.3% | -17 to +13 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 820,336 | 816,881 | -3,455 (-0.4%) | 52.4% | -88 to +59 |
| Spanish | 76,483 | 73,384 | -3,099 (-4.1%) | 81.2% | -35 to +19 |
| French, Haitian, Cajun | 9,583 | 8,360 | -1,223 (-12.8%) | 97.1% | -5 to +1 |
| West Germanic | 4,404 | 3,800 | -604 (-13.7%) | 98.0% | -3 to +0 |
| Korean | 1,701 | 1,569 | -132 (-7.8%) | 98.9% | -1 to +0 |
| Chinese | 7,911 | 7,504 | -407 (-5.1%) | 97.9% | -2 to +1 |
| Tagalog | 3,258 | 2,776 | -482 (-14.8%) | 97.6% | -1 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 406,572 | 406,946 | +374 (+0.1%) | 65.8% | -41 to +46 |
| Widowed | 52,370 | 50,885 | -1,485 (-2.8%) | 90.9% | -15 to +6 |
| Divorced or separated | 103,448 | 101,620 | -1,828 (-1.8%) | 81.6% | -25 to +18 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 343,805 | 340,992 | -2,813 (-0.8%) | 68.6% | -56 to +33 |
| Associate's degree | 60,312 | 59,651 | -661 (-1.1%) | 89.0% | -13 to +10 |
| Bachelor's degree | 147,773 | 146,993 | -780 (-0.5%) | 80.5% | -25 to +18 |
| Graduate or professional degree | 95,581 | 94,976 | -605 (-0.6%) | 85.3% | -17 to +11 |
| Doctorate | 15,240 | 14,251 | -989 (-6.5%) | 96.4% | -5 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 13,139 | 12,018 | -1,121 (-8.5%) | 91.7% | -12 to +5 |
| College undergraduate | 51,752 | 50,546 | -1,206 (-2.3%) | 87.6% | -17 to +10 |
| Graduate or professional school | 14,622 | 13,487 | -1,135 (-7.8%) | 94.3% | -10 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
