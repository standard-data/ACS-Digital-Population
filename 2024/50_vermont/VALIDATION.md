<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Vermont: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_50_vermont.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 545 | 545 |
| Households | 273,416 | 273,416 |
| Population | 647,106 | 645,858 |

1 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Addison County | 18,273 | 37,585 | [50001_addison.md](50001_addison.md) |
| Bennington County | 16,038 | 36,866 | [50003_bennington.md](50003_bennington.md) |
| Caledonia County | 14,032 | 30,557 | [50005_caledonia.md](50005_caledonia.md) |
| Chittenden County | 82,186 | 169,948 | [50007_chittenden.md](50007_chittenden.md) |
| Essex County | 2,863 | 6,008 | [50009_essex.md](50009_essex.md) |
| Franklin County | 20,519 | 50,466 | [50011_franklin.md](50011_franklin.md) |
| Grand Isle County | 3,163 | 7,434 | [50013_grand_isle.md](50013_grand_isle.md) |
| Lamoille County | 12,524 | 26,483 | [50015_lamoille.md](50015_lamoille.md) |
| Orange County | 13,319 | 29,793 | [50017_orange.md](50017_orange.md) |
| Orleans County | 12,849 | 27,645 | [50019_orleans.md](50019_orleans.md) |
| Rutland County | 27,363 | 59,966 | [50021_rutland.md](50021_rutland.md) |
| Washington County | 27,405 | 59,683 | [50023_washington.md](50023_washington.md) |
| Windham County | 21,592 | 45,755 | [50025_windham.md](50025_windham.md) |
| Windsor County | 26,207 | 57,669 | [50027_windsor.md](50027_windsor.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 273,416 | 273,416 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 298,333 | 298,333 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 5,457 | 5,457 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 3,497 | 3,497 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 15,963 | 15,963 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 18,910 | 18,874 | -36 (-0.2%) | 99.1% | +0 to +1 |
| $15,000 to $29,999 | 27,453 | 27,435 | -18 (-0.1%) | 99.4% | -1 to +0 |
| $30,000 to $44,999 | 26,938 | 26,920 | -18 (-0.1%) | 98.9% | +0 to +0 |
| $45,000 to $59,999 | 27,931 | 27,944 | +13 (+0.0%) | 99.6% | +0 to +0 |
| $60,000 to $74,999 | 26,298 | 26,311 | +13 (+0.0%) | 99.4% | +0 to +0 |
| $75,000 to $99,999 | 35,213 | 35,233 | +20 (+0.1%) | 99.8% | +0 to +0 |
| $100,000 to $124,999 | 30,300 | 30,313 | +13 (+0.0%) | 99.6% | +0 to +0 |
| $125,000 to $149,999 | 21,644 | 21,653 | +9 (+0.0%) | 100.0% | +0 to +0 |
| $150,000 to $199,999 | 28,498 | 28,490 | -8 (-0.0%) | 99.8% | +0 to +1 |
| $200,000 or more | 30,231 | 30,243 | +12 (+0.0%) | 99.4% | +0 to +1 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 84,729 | 84,350 | -379 (-0.4%) | 70.3% | -18 to +16 |
| 2 people | 108,788 | 108,966 | +178 (+0.2%) | 91.2% | -4 to +7 |
| 3 people | 37,290 | 37,135 | -155 (-0.4%) | 89.0% | -6 to +6 |
| 4 or more people | 42,609 | 42,965 | +356 (+0.8%) | 77.2% | -9 to +14 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 64,188 | 64,196 | +8 (+0.0%) | 99.6% | -1 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 16,881 | 16,570 | -311 (-1.8%) | 95.6% | -2 to +1 |
| 1 vehicle | 96,612 | 96,426 | -186 (-0.2%) | 86.8% | -10 to +6 |
| 2 vehicles | 112,497 | 112,765 | +268 (+0.2%) | 89.7% | -4 to +8 |
| 3 vehicles | 34,107 | 34,218 | +111 (+0.3%) | 95.0% | -2 to +4 |
| 4 or more vehicles | 13,319 | 13,437 | +118 (+0.9%) | 93.9% | -1 to +5 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 200,079 | 200,117 | +38 (+0.0%) | 94.1% | -3 to +3 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 647,106 | 645,858 | -1,248 (-0.2%) | 75.0% | -29 to +17 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 58,752 | 58,732 | -20 (-0.0%) | 96.9% | -4 to +3 |
| 10 to 19 | 78,336 | 78,114 | -222 (-0.3%) | 97.2% | -6 to +3 |
| 20 to 24 | 43,590 | 43,389 | -201 (-0.5%) | 98.5% | -3 to +1 |
| 25 to 29 | 37,554 | 37,518 | -36 (-0.1%) | 99.6% | -2 to +2 |
| 30 to 39 | 80,477 | 80,355 | -122 (-0.2%) | 98.9% | -3 to +3 |
| 40 to 49 | 74,785 | 74,681 | -104 (-0.1%) | 99.1% | -3 to +2 |
| 50 to 59 | 84,231 | 84,021 | -210 (-0.2%) | 98.5% | -4 to +2 |
| 60 to 69 | 96,318 | 96,170 | -148 (-0.2%) | 98.7% | -4 to +2 |
| 70 to 79 | 62,817 | 62,740 | -77 (-0.1%) | 100.0% | -3 to +1 |
| 80 and over | 30,246 | 30,138 | -108 (-0.4%) | 100.0% | -2 to +1 |
| 18 and over | 531,120 | 529,401 | -1,719 (-0.3%) | 76.0% | -34 to +15 |
| 21 and over | 499,474 | 498,769 | -705 (-0.1%) | 79.8% | -20 to +15 |
| 62 and over | 170,087 | 169,789 | -298 (-0.2%) | 97.4% | -6 to +2 |
| 67 and over | 120,254 | 120,095 | -159 (-0.1%) | 98.9% | -3 to +1 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 321,155 | 320,754 | -401 (-0.1%) | 88.6% | -13 to +10 |
| Female | 325,951 | 325,104 | -847 (-0.3%) | 87.2% | -16 to +9 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 4,681 | 4,675 | -6 (-0.1%) | 99.4% | +0 to +1 |
| Hispanic, Black | 198 | 114 | -84 (-42.4%) | 99.1% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 280 | 185 | -95 (-33.9%) | 99.3% | +0 to +0 |
| Hispanic, Asian | 223 | 119 | -104 (-46.6%) | 99.4% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 12 | 2 | -10 (-83.3%) | 100.0% | +0 to +0 |
| Hispanic, Other race | 2,262 | 2,168 | -94 (-4.2%) | 99.3% | +0 to +0 |
| Hispanic, Two or more races | 8,889 | 8,807 | -82 (-0.9%) | 99.1% | +0 to +1 |
| Not Hispanic, White | 582,031 | 581,808 | -223 (-0.0%) | 77.1% | -24 to +21 |
| Not Hispanic, Black | 7,118 | 6,900 | -218 (-3.1%) | 98.9% | +0 to +1 |
| Not Hispanic, American Indian and Alaska Native | 785 | 768 | -17 (-2.2%) | 99.8% | +0 to +0 |
| Not Hispanic, Asian | 11,520 | 11,420 | -100 (-0.9%) | 99.4% | +0 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 69 | 25 | -44 (-63.8%) | 99.6% | +0 to +0 |
| Not Hispanic, Other race | 2,532 | 2,470 | -62 (-2.4%) | 99.4% | +0 to +0 |
| Not Hispanic, Two or more races | 26,506 | 26,397 | -109 (-0.4%) | 98.7% | -1 to +1 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 332,501 | 332,100 | -401 (-0.1%) | 96.1% | -6 to +3 |
| Workers 16 to 64 | 301,222 | 300,865 | -357 (-0.1%) | 96.1% | -6 to +3 |
| Workers 65 and over | 31,279 | 31,235 | -44 (-0.1%) | 99.6% | +0 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 253,687 | 253,732 | +45 (+0.0%) | 88.6% | -9 to +14 |
| Public transit | 2,744 | 2,603 | -141 (-5.1%) | 99.4% | +0 to +0 |
| Bicycle | 2,410 | 2,086 | -324 (-13.4%) | 98.5% | +0 to +0 |
| Walked | 14,703 | 14,195 | -508 (-3.5%) | 96.9% | -3 to +1 |
| Worked from home | 56,230 | 56,123 | -107 (-0.2%) | 96.9% | -3 to +3 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 585,275 | 584,146 | -1,129 (-0.2%) | 69.2% | -30 to +22 |
| Spanish | 8,063 | 7,643 | -420 (-5.2%) | 97.8% | -2 to +1 |
| French, Haitian, Cajun | 7,522 | 7,449 | -73 (-1.0%) | 99.4% | -1 to +1 |
| West Germanic | 2,246 | 2,209 | -37 (-1.6%) | 99.8% | +0 to +0 |
| Korean | 447 | 309 | -138 (-30.9%) | 99.1% | +0 to +0 |
| Chinese | 1,404 | 1,301 | -103 (-7.3%) | 99.6% | +0 to +0 |
| Tagalog | 751 | 573 | -178 (-23.7%) | 99.1% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 264,875 | 265,000 | +125 (+0.0%) | 88.8% | -11 to +11 |
| Widowed | 30,087 | 29,752 | -335 (-1.1%) | 98.2% | -3 to +2 |
| Divorced or separated | 73,532 | 73,152 | -380 (-0.5%) | 94.9% | -6 to +4 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 198,481 | 198,151 | -330 (-0.2%) | 90.5% | -11 to +8 |
| Associate's degree | 40,015 | 39,703 | -312 (-0.8%) | 97.8% | -4 to +2 |
| Bachelor's degree | 117,628 | 117,306 | -322 (-0.3%) | 92.1% | -9 to +7 |
| Graduate or professional degree | 75,646 | 75,115 | -531 (-0.7%) | 94.5% | -8 to +4 |
| Doctorate | 10,967 | 10,827 | -140 (-1.3%) | 99.1% | -1 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 9,271 | 8,903 | -368 (-4.0%) | 97.6% | -4 to +1 |
| College undergraduate | 36,652 | 35,852 | -800 (-2.2%) | 95.8% | -5 to +2 |
| Graduate or professional school | 8,797 | 8,544 | -253 (-2.9%) | 97.8% | -1 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
