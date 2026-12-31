<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# District of Columbia: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_11_district_of_columbia.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 554 | 554 |
| Households | 324,491 | 324,491 |
| Population | 681,294 | 675,866 |

8 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| District of Columbia | 358,772 | 675,866 | [11001_district_of_columbia.md](11001_district_of_columbia.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 324,491 | 324,491 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 358,772 | 358,772 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 5,493 | 5,493 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 9,360 | 9,360 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 19,428 | 19,428 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 34,523 | 34,577 | +54 (+0.2%) | 94.8% | -2 to +3 |
| $15,000 to $29,999 | 20,949 | 20,844 | -105 (-0.5%) | 96.6% | -1 to +2 |
| $30,000 to $44,999 | 19,980 | 19,985 | +5 (+0.0%) | 95.8% | -2 to +2 |
| $45,000 to $59,999 | 20,940 | 20,749 | -191 (-0.9%) | 96.0% | -2 to +1 |
| $60,000 to $74,999 | 20,882 | 20,974 | +92 (+0.4%) | 98.0% | -1 to +2 |
| $75,000 to $99,999 | 32,881 | 32,840 | -41 (-0.1%) | 96.8% | -2 to +2 |
| $100,000 to $124,999 | 28,277 | 28,377 | +100 (+0.4%) | 96.0% | -1 to +2 |
| $125,000 to $149,999 | 24,219 | 24,087 | -132 (-0.5%) | 95.8% | -1 to +1 |
| $150,000 to $199,999 | 35,050 | 35,258 | +208 (+0.6%) | 96.4% | -1 to +3 |
| $200,000 or more | 86,790 | 86,800 | +10 (+0.0%) | 92.4% | -2 to +5 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 153,560 | 153,460 | -100 (-0.1%) | 50.0% | -25 to +27 |
| 2 people | 95,544 | 95,333 | -211 (-0.2%) | 75.6% | -13 to +11 |
| 3 people | 36,106 | 35,811 | -295 (-0.8%) | 83.6% | -10 to +9 |
| 4 or more people | 39,281 | 39,887 | +606 (+1.5%) | 70.6% | -13 to +20 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 65,192 | 64,961 | -231 (-0.4%) | 92.6% | -5 to +4 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 116,851 | 116,615 | -236 (-0.2%) | 76.7% | -17 to +15 |
| 1 vehicle | 150,702 | 151,968 | +1,266 (+0.8%) | 73.5% | -16 to +24 |
| 2 vehicles | 46,437 | 46,442 | +5 (+0.0%) | 75.3% | -13 to +14 |
| 3 vehicles | 7,517 | 7,119 | -398 (-5.3%) | 91.9% | -7 to +3 |
| 4 or more vehicles | 2,984 | 2,347 | -637 (-21.3%) | 94.6% | -2 to +1 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 134,683 | 133,379 | -1,304 (-1.0%) | 84.7% | -17 to +3 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 681,294 | 675,866 | -5,428 (-0.8%) | 56.7% | -65 to +25 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 77,236 | 75,065 | -2,171 (-2.8%) | 84.3% | -30 to +9 |
| 10 to 19 | 69,439 | 67,110 | -2,329 (-3.4%) | 87.7% | -21 to +8 |
| 20 to 24 | 45,700 | 46,537 | +837 (+1.8%) | 95.3% | -3 to +4 |
| 25 to 29 | 73,031 | 72,530 | -501 (-0.7%) | 94.2% | -7 to +5 |
| 30 to 39 | 139,658 | 139,887 | +229 (+0.2%) | 87.7% | -11 to +13 |
| 40 to 49 | 88,760 | 88,221 | -539 (-0.6%) | 93.0% | -9 to +6 |
| 50 to 59 | 67,765 | 67,450 | -315 (-0.5%) | 92.8% | -9 to +5 |
| 60 to 69 | 60,043 | 59,885 | -158 (-0.3%) | 95.8% | -6 to +4 |
| 70 to 79 | 39,653 | 39,417 | -236 (-0.6%) | 97.8% | -4 to +2 |
| 80 and over | 20,009 | 19,764 | -245 (-1.2%) | 98.4% | -3 to +1 |
| 18 and over | 553,980 | 553,103 | -877 (-0.2%) | 61.9% | -39 to +26 |
| 21 and over | 526,716 | 525,459 | -1,257 (-0.2%) | 64.4% | -34 to +27 |
| 62 and over | 106,718 | 106,217 | -501 (-0.5%) | 93.0% | -10 to +6 |
| 67 and over | 75,043 | 74,709 | -334 (-0.4%) | 96.0% | -7 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 323,822 | 320,226 | -3,596 (-1.1%) | 74.9% | -36 to +13 |
| Female | 357,472 | 355,640 | -1,832 (-0.5%) | 72.0% | -34 to +19 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 9,658 | 9,569 | -89 (-0.9%) | 97.8% | -1 to +1 |
| Hispanic, Black | 3,495 | 3,095 | -400 (-11.4%) | 98.0% | -1 to +0 |
| Hispanic, American Indian and Alaska Native | 1,851 | 1,430 | -421 (-22.7%) | 98.4% | +0 to +0 |
| Hispanic, Asian | 454 | 220 | -234 (-51.5%) | 99.1% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 75 | 43 | -32 (-42.7%) | 99.8% | +0 to +0 |
| Hispanic, Other race | 33,241 | 30,092 | -3,149 (-9.5%) | 94.8% | -7 to +2 |
| Hispanic, Two or more races | 32,378 | 31,900 | -478 (-1.5%) | 94.6% | -7 to +3 |
| Not Hispanic, White | 248,392 | 249,816 | +1,424 (+0.6%) | 82.5% | -12 to +22 |
| Not Hispanic, Black | 283,502 | 282,947 | -555 (-0.2%) | 75.1% | -38 to +23 |
| Not Hispanic, American Indian and Alaska Native | 677 | 543 | -134 (-19.8%) | 98.9% | +0 to +0 |
| Not Hispanic, Asian | 29,294 | 29,063 | -231 (-0.8%) | 97.5% | -2 to +3 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 261 | 147 | -114 (-43.7%) | 99.1% | +0 to +0 |
| Not Hispanic, Other race | 4,743 | 4,386 | -357 (-7.5%) | 98.6% | -1 to +0 |
| Not Hispanic, Two or more races | 33,273 | 32,615 | -658 (-2.0%) | 96.6% | -5 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 373,183 | 372,681 | -502 (-0.1%) | 84.5% | -22 to +12 |
| Workers 16 to 64 | 353,196 | 352,797 | -399 (-0.1%) | 84.5% | -20 to +12 |
| Workers 65 and over | 19,987 | 19,884 | -103 (-0.5%) | 99.3% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 117,527 | 117,081 | -446 (-0.4%) | 80.0% | -21 to +23 |
| Public transit | 75,680 | 75,812 | +132 (+0.2%) | 81.0% | -17 to +22 |
| Bicycle | 12,158 | 11,907 | -251 (-2.1%) | 98.2% | -4 to +2 |
| Walked | 35,337 | 35,358 | +21 (+0.1%) | 93.1% | -7 to +5 |
| Worked from home | 123,146 | 122,244 | -902 (-0.7%) | 81.9% | -25 to +17 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 518,478 | 517,715 | -763 (-0.1%) | 56.9% | -75 to +57 |
| Spanish | 60,423 | 58,356 | -2,067 (-3.4%) | 83.8% | -33 to +17 |
| French, Haitian, Cajun | 10,993 | 10,061 | -932 (-8.5%) | 95.5% | -6 to +2 |
| West Germanic | 2,759 | 2,756 | -3 (-0.1%) | 99.3% | -1 to +1 |
| Korean | 2,206 | 1,906 | -300 (-13.6%) | 97.8% | -1 to +0 |
| Chinese | 5,861 | 5,230 | -631 (-10.8%) | 97.3% | -3 to +1 |
| Tagalog | 1,349 | 1,279 | -70 (-5.2%) | 99.3% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 176,552 | 174,864 | -1,688 (-1.0%) | 73.8% | -44 to +29 |
| Widowed | 21,039 | 20,021 | -1,018 (-4.8%) | 93.5% | -12 to +4 |
| Divorced or separated | 56,660 | 55,682 | -978 (-1.7%) | 86.6% | -25 to +10 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 125,635 | 124,606 | -1,029 (-0.8%) | 73.6% | -40 to +33 |
| Associate's degree | 13,275 | 12,481 | -794 (-6.0%) | 93.3% | -10 to +5 |
| Bachelor's degree | 128,179 | 128,128 | -51 (-0.0%) | 77.3% | -22 to +23 |
| Graduate or professional degree | 162,594 | 162,963 | +369 (+0.2%) | 76.9% | -24 to +28 |
| Doctorate | 23,341 | 23,270 | -71 (-0.3%) | 95.1% | -5 to +6 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 14,403 | 13,344 | -1,059 (-7.4%) | 89.5% | -19 to +5 |
| College undergraduate | 37,789 | 37,255 | -534 (-1.4%) | 90.3% | -15 to +5 |
| Graduate or professional school | 22,757 | 21,977 | -780 (-3.4%) | 92.4% | -11 to +5 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
