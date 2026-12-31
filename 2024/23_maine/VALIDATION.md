<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Maine: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_23_maine.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 1,174 | 1,174 |
| Households | 597,159 | 597,141 |
| Population | 1,387,817 | 1,386,137 |

4 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Androscoggin County | 51,143 | 112,911 | [23001_androscoggin.md](23001_androscoggin.md) |
| Aroostook County | 31,798 | 67,140 | [23003_aroostook.md](23003_aroostook.md) |
| Cumberland County | 141,922 | 307,814 | [23005_cumberland.md](23005_cumberland.md) |
| Franklin County | 13,925 | 30,242 | [23007_franklin.md](23007_franklin.md) |
| Hancock County | 27,237 | 56,481 | [23009_hancock.md](23009_hancock.md) |
| Kennebec County | 58,714 | 126,501 | [23011_kennebec.md](23011_kennebec.md) |
| Knox County | 20,291 | 41,044 | [23013_knox.md](23013_knox.md) |
| Lincoln County | 17,368 | 36,154 | [23015_lincoln.md](23015_lincoln.md) |
| Oxford County | 25,041 | 58,882 | [23017_oxford.md](23017_oxford.md) |
| Penobscot County | 72,563 | 154,838 | [23019_penobscot.md](23019_penobscot.md) |
| Piscataquis County | 8,735 | 17,640 | [23021_piscataquis.md](23021_piscataquis.md) |
| Sagadahoc County | 16,787 | 37,451 | [23023_sagadahoc.md](23023_sagadahoc.md) |
| Somerset County | 24,010 | 51,254 | [23025_somerset.md](23025_somerset.md) |
| Waldo County | 18,282 | 39,871 | [23027_waldo.md](23027_waldo.md) |
| Washington County | 15,226 | 31,389 | [23029_washington.md](23029_washington.md) |
| York County | 94,858 | 216,525 | [23031_york.md](23031_york.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 597,159 | 597,141 | -18 (-0.0%) | 99.9% | +0 to +0 |
| Households plus group-quarters residents | 637,900 | 637,900 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 15,551 | 15,551 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 6,014 | 6,014 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 19,176 | 19,194 | +18 (+0.1%) | 99.9% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 46,968 | 46,918 | -50 (-0.1%) | 98.5% | -0 to +0 |
| $15,000 to $29,999 | 63,961 | 63,731 | -230 (-0.4%) | 98.5% | +0 to +1 |
| $30,000 to $44,999 | 66,034 | 66,052 | +18 (+0.0%) | 98.7% | -1 to +1 |
| $45,000 to $59,999 | 64,106 | 64,218 | +112 (+0.2%) | 99.0% | +0 to +1 |
| $60,000 to $74,999 | 58,591 | 58,638 | +47 (+0.1%) | 99.1% | +0 to +1 |
| $75,000 to $99,999 | 77,552 | 77,603 | +51 (+0.1%) | 98.2% | -1 to +1 |
| $100,000 to $124,999 | 64,329 | 64,260 | -69 (-0.1%) | 98.6% | +0 to +1 |
| $125,000 to $149,999 | 45,349 | 45,356 | +7 (+0.0%) | 99.1% | +0 to +1 |
| $150,000 to $199,999 | 54,263 | 54,323 | +60 (+0.1%) | 99.6% | +0 to +1 |
| $200,000 or more | 56,006 | 56,042 | +36 (+0.1%) | 99.2% | +0 to +1 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 183,618 | 184,342 | +724 (+0.4%) | 74.1% | -13 to +16 |
| 2 people | 233,264 | 233,760 | +496 (+0.2%) | 90.9% | -4 to +6 |
| 3 people | 83,196 | 82,813 | -383 (-0.5%) | 89.5% | -7 to +4 |
| 4 or more people | 97,081 | 96,226 | -855 (-0.9%) | 82.4% | -11 to +7 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 141,604 | 141,492 | -112 (-0.1%) | 98.3% | -1 to +0 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 40,455 | 39,474 | -981 (-2.4%) | 94.5% | -4 to +1 |
| 1 vehicle | 200,419 | 200,653 | +234 (+0.1%) | 88.2% | -7 to +7 |
| 2 vehicles | 237,980 | 238,537 | +557 (+0.2%) | 88.8% | -5 to +8 |
| 3 vehicles | 82,627 | 82,588 | -39 (-0.0%) | 93.2% | -3 to +4 |
| 4 or more vehicles | 35,678 | 35,889 | +211 (+0.6%) | 95.5% | -1 to +3 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 443,573 | 444,083 | +510 (+0.1%) | 91.0% | -6 to +4 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 1,387,817 | 1,386,137 | -1,680 (-0.1%) | 77.9% | -25 to +21 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 132,362 | 132,052 | -310 (-0.2%) | 96.6% | -3 to +4 |
| 10 to 19 | 151,933 | 152,068 | +135 (+0.1%) | 95.5% | -3 to +6 |
| 20 to 24 | 77,272 | 76,716 | -556 (-0.7%) | 97.7% | -2 to +1 |
| 25 to 29 | 79,630 | 79,124 | -506 (-0.6%) | 98.4% | -3 to +1 |
| 30 to 39 | 173,085 | 172,937 | -148 (-0.1%) | 98.1% | -3 to +3 |
| 40 to 49 | 162,960 | 162,727 | -233 (-0.1%) | 97.9% | -3 to +3 |
| 50 to 59 | 188,949 | 188,961 | +12 (+0.0%) | 97.8% | -4 to +3 |
| 60 to 69 | 212,581 | 212,596 | +15 (+0.0%) | 98.4% | -3 to +4 |
| 70 to 79 | 141,424 | 141,432 | +8 (+0.0%) | 99.2% | -2 to +2 |
| 80 and over | 67,621 | 67,524 | -97 (-0.1%) | 99.5% | -1 to +1 |
| 18 and over | 1,137,277 | 1,135,453 | -1,824 (-0.2%) | 80.2% | -26 to +15 |
| 21 and over | 1,086,541 | 1,085,608 | -933 (-0.1%) | 82.3% | -20 to +14 |
| 62 and over | 376,382 | 375,841 | -541 (-0.1%) | 97.1% | -5 to +2 |
| 67 and over | 268,825 | 268,381 | -444 (-0.2%) | 98.3% | -3 to +2 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 683,883 | 682,756 | -1,127 (-0.2%) | 87.5% | -13 to +11 |
| Female | 703,934 | 703,381 | -553 (-0.1%) | 87.5% | -12 to +12 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 8,083 | 8,000 | -83 (-1.0%) | 99.6% | +0 to +1 |
| Hispanic, Black | 581 | 454 | -127 (-21.9%) | 99.7% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 1,085 | 708 | -377 (-34.7%) | 98.9% | +0 to +0 |
| Hispanic, Asian | 152 | 69 | -83 (-54.6%) | 99.7% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 22 | 2 | -20 (-90.9%) | 100.0% | +0 to +0 |
| Hispanic, Other race | 5,507 | 4,664 | -843 (-15.3%) | 98.5% | +0 to +0 |
| Hispanic, Two or more races | 14,836 | 14,449 | -387 (-2.6%) | 98.9% | +0 to +1 |
| Not Hispanic, White | 1,247,805 | 1,250,504 | +2,699 (+0.2%) | 77.4% | -17 to +28 |
| Not Hispanic, Black | 24,846 | 23,277 | -1,569 (-6.3%) | 98.0% | +0 to +1 |
| Not Hispanic, American Indian and Alaska Native | 4,746 | 4,444 | -302 (-6.4%) | 99.6% | +0 to +0 |
| Not Hispanic, Asian | 15,854 | 15,529 | -325 (-2.0%) | 98.9% | -1 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 355 | 202 | -153 (-43.1%) | 99.7% | +0 to +0 |
| Not Hispanic, Other race | 5,054 | 4,669 | -385 (-7.6%) | 99.2% | +0 to +0 |
| Not Hispanic, Two or more races | 58,891 | 59,166 | +275 (+0.5%) | 98.6% | +0 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 679,677 | 678,370 | -1,307 (-0.2%) | 94.8% | -8 to +3 |
| Workers 16 to 64 | 623,057 | 621,707 | -1,350 (-0.2%) | 94.9% | -8 to +3 |
| Workers 65 and over | 56,620 | 56,663 | +43 (+0.1%) | 99.7% | +0 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 535,399 | 534,850 | -549 (-0.1%) | 88.7% | -12 to +13 |
| Public transit | 3,157 | 2,791 | -366 (-11.6%) | 98.6% | +0 to +0 |
| Bicycle | 2,099 | 1,727 | -372 (-17.7%) | 99.2% | +0 to +0 |
| Walked | 23,442 | 22,727 | -715 (-3.1%) | 96.7% | -2 to +1 |
| Worked from home | 107,940 | 107,120 | -820 (-0.8%) | 95.6% | -5 to +3 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 1,245,787 | 1,246,267 | +480 (+0.0%) | 70.0% | -32 to +33 |
| Spanish | 13,107 | 12,024 | -1,083 (-8.3%) | 97.4% | -2 to +1 |
| French, Haitian, Cajun | 30,936 | 30,457 | -479 (-1.5%) | 97.6% | -2 to +1 |
| West Germanic | 4,975 | 4,167 | -808 (-16.2%) | 99.1% | +0 to +0 |
| Korean | 601 | 493 | -108 (-18.0%) | 99.7% | +0 to +0 |
| Chinese | 2,893 | 2,418 | -475 (-16.4%) | 98.6% | +0 to +0 |
| Tagalog | 1,571 | 1,204 | -367 (-23.4%) | 98.9% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 599,700 | 599,778 | +78 (+0.0%) | 85.5% | -17 to +17 |
| Widowed | 72,454 | 72,222 | -232 (-0.3%) | 97.8% | -3 to +3 |
| Divorced or separated | 167,089 | 166,240 | -849 (-0.5%) | 93.1% | -10 to +6 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 494,680 | 494,337 | -343 (-0.1%) | 87.4% | -12 to +14 |
| Associate's degree | 106,362 | 105,941 | -421 (-0.4%) | 95.3% | -5 to +4 |
| Bachelor's degree | 230,761 | 229,556 | -1,205 (-0.5%) | 92.4% | -10 to +7 |
| Graduate or professional degree | 123,117 | 122,303 | -814 (-0.7%) | 95.5% | -6 to +4 |
| Doctorate | 17,518 | 17,141 | -377 (-2.2%) | 98.1% | -1 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 14,169 | 13,564 | -605 (-4.3%) | 98.1% | -2 to +1 |
| College undergraduate | 64,879 | 63,815 | -1,064 (-1.6%) | 94.1% | -7 to +3 |
| Graduate or professional school | 15,943 | 15,250 | -693 (-4.3%) | 97.4% | -2 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
