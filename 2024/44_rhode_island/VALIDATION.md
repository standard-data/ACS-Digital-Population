<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Rhode Island: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_44_rhode_island.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 785 | 785 |
| Households | 441,570 | 441,570 |
| Population | 1,101,801 | 1,095,177 |

5 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Bristol County | 23,745 | 50,643 | [44001_bristol.md](44001_bristol.md) |
| Kent County | 74,799 | 171,675 | [44003_kent.md](44003_kent.md) |
| Newport County | 40,800 | 84,688 | [44005_newport.md](44005_newport.md) |
| Providence County | 286,965 | 657,627 | [44007_providence.md](44007_providence.md) |
| Washington County | 59,894 | 130,544 | [44009_washington.md](44009_washington.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 441,570 | 441,570 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 486,203 | 486,203 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 12,057 | 12,060 | +3 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 7,249 | 7,249 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 25,327 | 25,324 | -3 (-0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 38,411 | 38,453 | +42 (+0.1%) | 93.6% | -4 to +4 |
| $15,000 to $29,999 | 39,129 | 38,839 | -290 (-0.7%) | 95.4% | -3 to +2 |
| $30,000 to $44,999 | 37,856 | 37,563 | -293 (-0.8%) | 94.1% | -3 to +2 |
| $45,000 to $59,999 | 38,546 | 38,466 | -80 (-0.2%) | 95.7% | -2 to +3 |
| $60,000 to $74,999 | 37,858 | 37,922 | +64 (+0.2%) | 94.4% | -1 to +3 |
| $75,000 to $99,999 | 55,396 | 55,595 | +199 (+0.4%) | 93.5% | -2 to +5 |
| $100,000 to $124,999 | 45,806 | 45,921 | +115 (+0.3%) | 95.2% | -2 to +3 |
| $125,000 to $149,999 | 38,370 | 38,242 | -128 (-0.3%) | 96.1% | -1 to +2 |
| $150,000 to $199,999 | 49,183 | 49,454 | +271 (+0.6%) | 95.9% | -1 to +3 |
| $200,000 or more | 61,015 | 61,115 | +100 (+0.2%) | 94.4% | -1 to +4 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 134,164 | 133,456 | -708 (-0.5%) | 66.0% | -20 to +18 |
| 2 people | 151,592 | 151,749 | +157 (+0.1%) | 78.0% | -11 to +12 |
| 3 people | 69,062 | 69,031 | -31 (-0.0%) | 83.2% | -8 to +10 |
| 4 or more people | 86,752 | 87,334 | +582 (+0.7%) | 68.2% | -17 to +23 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 117,871 | 117,170 | -701 (-0.6%) | 91.2% | -7 to +3 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 40,376 | 39,124 | -1,252 (-3.1%) | 82.7% | -18 to +7 |
| 1 vehicle | 160,087 | 160,835 | +748 (+0.5%) | 68.9% | -23 to +25 |
| 2 vehicles | 161,406 | 162,774 | +1,368 (+0.8%) | 70.6% | -15 to +27 |
| 3 vehicles | 55,349 | 55,024 | -325 (-0.6%) | 79.5% | -16 to +13 |
| 4 or more vehicles | 24,352 | 23,813 | -539 (-2.2%) | 87.9% | -11 to +6 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 281,002 | 279,291 | -1,711 (-0.6%) | 79.4% | -22 to +8 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 1,101,801 | 1,095,177 | -6,624 (-0.6%) | 63.9% | -74 to +28 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 110,016 | 108,803 | -1,213 (-1.1%) | 86.1% | -23 to +14 |
| 10 to 19 | 132,437 | 133,027 | +590 (+0.4%) | 87.8% | -11 to +19 |
| 20 to 24 | 75,547 | 74,343 | -1,204 (-1.6%) | 93.1% | -10 to +4 |
| 25 to 29 | 73,355 | 72,805 | -550 (-0.7%) | 93.5% | -8 to +4 |
| 30 to 39 | 151,463 | 150,281 | -1,182 (-0.8%) | 88.8% | -19 to +8 |
| 40 to 49 | 129,946 | 128,972 | -974 (-0.7%) | 90.8% | -12 to +8 |
| 50 to 59 | 143,846 | 143,200 | -646 (-0.4%) | 90.8% | -11 to +8 |
| 60 to 69 | 146,594 | 145,835 | -759 (-0.5%) | 94.1% | -10 to +5 |
| 70 to 79 | 90,626 | 90,188 | -438 (-0.5%) | 97.5% | -5 to +3 |
| 80 and over | 47,971 | 47,723 | -248 (-0.5%) | 98.6% | -3 to +2 |
| 18 and over | 894,376 | 889,278 | -5,098 (-0.6%) | 65.4% | -56 to +23 |
| 21 and over | 841,734 | 836,658 | -5,076 (-0.6%) | 64.6% | -48 to +22 |
| 62 and over | 253,085 | 252,108 | -977 (-0.4%) | 90.1% | -13 to +8 |
| 67 and over | 178,086 | 177,225 | -861 (-0.5%) | 94.3% | -9 to +4 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 540,637 | 537,197 | -3,440 (-0.6%) | 74.0% | -42 to +18 |
| Female | 561,164 | 557,980 | -3,184 (-0.6%) | 74.3% | -45 to +21 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 26,044 | 24,916 | -1,128 (-4.3%) | 96.7% | -2 to +1 |
| Hispanic, Black | 6,917 | 6,343 | -574 (-8.3%) | 97.6% | -1 to +0 |
| Hispanic, American Indian and Alaska Native | 3,809 | 3,189 | -620 (-16.3%) | 98.3% | +0 to +0 |
| Hispanic, Asian | 735 | 567 | -168 (-22.9%) | 99.5% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 201 | 79 | -122 (-60.7%) | 99.4% | +0 to +0 |
| Hispanic, Other race | 77,001 | 75,880 | -1,121 (-1.5%) | 90.4% | -14 to +8 |
| Hispanic, Two or more races | 80,208 | 78,611 | -1,597 (-2.0%) | 90.7% | -16 to +6 |
| Not Hispanic, White | 749,439 | 751,952 | +2,513 (+0.3%) | 72.9% | -22 to +39 |
| Not Hispanic, Black | 54,225 | 53,073 | -1,152 (-2.1%) | 92.9% | -13 to +4 |
| Not Hispanic, American Indian and Alaska Native | 1,621 | 1,339 | -282 (-17.4%) | 99.1% | +0 to +0 |
| Not Hispanic, Asian | 38,127 | 37,595 | -532 (-1.4%) | 96.3% | -5 to +2 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 643 | 188 | -455 (-70.8%) | 99.1% | +0 to +0 |
| Not Hispanic, Other race | 9,165 | 8,607 | -558 (-6.1%) | 97.7% | -1 to +1 |
| Not Hispanic, Two or more races | 53,666 | 52,838 | -828 (-1.5%) | 95.2% | -7 to +3 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 547,074 | 544,396 | -2,678 (-0.5%) | 83.4% | -29 to +6 |
| Workers 16 to 64 | 507,546 | 504,967 | -2,579 (-0.5%) | 83.6% | -28 to +6 |
| Workers 65 and over | 39,528 | 39,429 | -99 (-0.3%) | 99.2% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 439,065 | 437,659 | -1,406 (-0.3%) | 72.0% | -37 to +35 |
| Public transit | 9,405 | 8,379 | -1,026 (-10.9%) | 94.8% | -8 to +3 |
| Bicycle | 2,225 | 1,897 | -328 (-14.7%) | 98.0% | +0 to +1 |
| Walked | 15,438 | 14,214 | -1,224 (-7.9%) | 92.7% | -13 to +3 |
| Worked from home | 71,064 | 70,302 | -762 (-1.1%) | 88.3% | -15 to +10 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 806,534 | 805,938 | -596 (-0.1%) | 55.7% | -76 to +72 |
| Spanish | 141,693 | 137,790 | -3,903 (-2.8%) | 77.5% | -61 to +26 |
| French, Haitian, Cajun | 15,859 | 14,296 | -1,563 (-9.9%) | 92.7% | -12 to +4 |
| West Germanic | 1,561 | 1,454 | -107 (-6.9%) | 99.6% | -1 to +0 |
| Korean | 1,333 | 1,046 | -287 (-21.5%) | 98.7% | +0 to +0 |
| Chinese | 7,190 | 6,864 | -326 (-4.5%) | 96.9% | -2 to +1 |
| Tagalog | 2,214 | 1,610 | -604 (-27.3%) | 98.0% | -1 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 413,989 | 414,221 | +232 (+0.1%) | 68.7% | -49 to +49 |
| Widowed | 54,075 | 52,592 | -1,483 (-2.7%) | 91.1% | -15 to +6 |
| Divorced or separated | 114,761 | 113,277 | -1,484 (-1.3%) | 81.4% | -28 to +17 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 344,737 | 342,080 | -2,657 (-0.8%) | 69.0% | -61 to +39 |
| Associate's degree | 62,513 | 60,953 | -1,560 (-2.5%) | 88.2% | -19 to +9 |
| Bachelor's degree | 175,357 | 174,650 | -707 (-0.4%) | 75.8% | -26 to +27 |
| Graduate or professional degree | 104,802 | 103,754 | -1,048 (-1.0%) | 86.5% | -18 to +11 |
| Doctorate | 15,679 | 15,316 | -363 (-2.3%) | 96.8% | -4 to +3 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 13,648 | 11,933 | -1,715 (-12.6%) | 92.1% | -16 to +2 |
| College undergraduate | 72,028 | 69,375 | -2,653 (-3.7%) | 83.9% | -32 to +11 |
| Graduate or professional school | 19,782 | 18,715 | -1,067 (-5.4%) | 94.3% | -8 to +4 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
