<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Nevada: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_32_nevada.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 1,947 | 1,947 |
| Households | 1,202,593 | 1,202,595 |
| Population | 3,184,612 | 3,164,635 |

19 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Churchill County | 9,988 | 25,195 | [32001_churchill.md](32001_churchill.md) |
| Clark County | 882,019 | 2,314,204 | [32003_clark.md](32003_clark.md) |
| Douglas County | 21,597 | 49,575 | [32005_douglas.md](32005_douglas.md) |
| Elko County | 20,455 | 53,377 | [32007_elko.md](32007_elko.md) |
| Esmeralda County | 509 | 1,035 | [32009_esmeralda.md](32009_esmeralda.md) |
| Eureka County | 628 | 1,498 | [32011_eureka.md](32011_eureka.md) |
| Humboldt County | 7,071 | 17,262 | [32013_humboldt.md](32013_humboldt.md) |
| Lander County | 2,173 | 5,667 | [32015_lander.md](32015_lander.md) |
| Lincoln County | 2,061 | 4,337 | [32017_lincoln.md](32017_lincoln.md) |
| Lyon County | 24,008 | 61,460 | [32019_lyon.md](32019_lyon.md) |
| Mineral County | 1,925 | 4,488 | [32021_mineral.md](32021_mineral.md) |
| Nye County | 23,330 | 54,146 | [32023_nye.md](32023_nye.md) |
| Pershing County | 3,497 | 6,359 | [32027_pershing.md](32027_pershing.md) |
| Storey County | 1,916 | 4,115 | [32029_storey.md](32029_storey.md) |
| Washoe County | 206,414 | 494,810 | [32031_washoe.md](32031_washoe.md) |
| White Pine County | 4,722 | 8,726 | [32033_white_pine.md](32033_white_pine.md) |
| Carson City | 26,632 | 58,381 | [32510_carson_city.md](32510_carson_city.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 1,202,593 | 1,202,595 | +2 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 1,238,945 | 1,238,945 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 25,134 | 25,134 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 6,808 | 6,806 | -2 (-0.0%) | 100.0% | +0 to +0 |
| College housing | 4,410 | 4,410 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 95,967 | 95,537 | -430 (-0.4%) | 97.2% | -2 to +1 |
| $15,000 to $29,999 | 110,450 | 109,872 | -578 (-0.5%) | 96.6% | -2 to +1 |
| $30,000 to $44,999 | 130,172 | 129,783 | -389 (-0.3%) | 96.8% | -2 to +1 |
| $45,000 to $59,999 | 122,990 | 122,829 | -161 (-0.1%) | 96.5% | -2 to +1 |
| $60,000 to $74,999 | 118,008 | 117,885 | -123 (-0.1%) | 97.1% | -1 to +2 |
| $75,000 to $99,999 | 162,788 | 163,259 | +471 (+0.3%) | 96.7% | -1 to +3 |
| $100,000 to $124,999 | 127,391 | 127,764 | +373 (+0.3%) | 96.6% | -1 to +3 |
| $125,000 to $149,999 | 91,763 | 91,727 | -36 (-0.0%) | 97.1% | -1 to +2 |
| $150,000 to $199,999 | 111,917 | 112,379 | +462 (+0.4%) | 97.3% | -1 to +3 |
| $200,000 or more | 131,147 | 131,560 | +413 (+0.3%) | 97.5% | +0 to +2 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 336,506 | 330,639 | -5,867 (-1.7%) | 73.2% | -19 to +5 |
| 2 people | 403,958 | 403,151 | -807 (-0.2%) | 86.0% | -9 to +6 |
| 3 people | 188,014 | 188,903 | +889 (+0.5%) | 91.6% | -4 to +6 |
| 4 or more people | 274,115 | 279,902 | +5,787 (+2.1%) | 73.3% | -6 to +21 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 351,409 | 351,147 | -262 (-0.1%) | 96.5% | -2 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 84,575 | 82,199 | -2,376 (-2.8%) | 91.7% | -7 to +3 |
| 1 vehicle | 416,012 | 414,570 | -1,442 (-0.3%) | 77.9% | -18 to +11 |
| 2 vehicles | 433,483 | 435,238 | +1,755 (+0.4%) | 76.1% | -11 to +19 |
| 3 vehicles | 178,258 | 180,021 | +1,763 (+1.0%) | 81.9% | -9 to +13 |
| 4 or more vehicles | 90,265 | 90,567 | +302 (+0.3%) | 85.3% | -7 to +9 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 721,197 | 718,223 | -2,974 (-0.4%) | 82.4% | -19 to +5 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 3,184,612 | 3,164,635 | -19,977 (-0.6%) | 71.8% | -62 to +5 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 363,059 | 360,007 | -3,052 (-0.8%) | 92.2% | -12 to +5 |
| 10 to 19 | 398,570 | 396,666 | -1,904 (-0.5%) | 92.0% | -11 to +6 |
| 20 to 24 | 186,031 | 184,439 | -1,592 (-0.9%) | 95.8% | -6 to +3 |
| 25 to 29 | 220,157 | 218,072 | -2,085 (-0.9%) | 95.8% | -7 to +2 |
| 30 to 39 | 463,339 | 460,622 | -2,717 (-0.6%) | 92.6% | -11 to +4 |
| 40 to 49 | 412,670 | 409,880 | -2,790 (-0.7%) | 93.3% | -11 to +3 |
| 50 to 59 | 402,325 | 399,896 | -2,429 (-0.6%) | 94.3% | -9 to +3 |
| 60 to 69 | 374,814 | 373,253 | -1,561 (-0.4%) | 96.1% | -7 to +3 |
| 70 to 79 | 255,902 | 254,715 | -1,187 (-0.5%) | 98.2% | -5 to +2 |
| 80 and over | 107,745 | 107,085 | -660 (-0.6%) | 98.9% | -3 to +1 |
| 18 and over | 2,492,153 | 2,476,943 | -15,210 (-0.6%) | 70.1% | -50 to +11 |
| 21 and over | 2,385,271 | 2,370,821 | -14,450 (-0.6%) | 70.9% | -44 to +12 |
| 62 and over | 658,253 | 655,597 | -2,656 (-0.4%) | 93.9% | -11 to +3 |
| 67 and over | 466,430 | 464,985 | -1,445 (-0.3%) | 95.9% | -8 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 1,604,417 | 1,592,906 | -11,511 (-0.7%) | 81.8% | -35 to +4 |
| Female | 1,580,195 | 1,571,729 | -8,466 (-0.5%) | 82.9% | -31 to +6 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 160,391 | 158,220 | -2,171 (-1.4%) | 96.5% | -5 to +1 |
| Hispanic, Black | 12,211 | 10,724 | -1,487 (-12.2%) | 98.5% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 25,390 | 24,265 | -1,125 (-4.4%) | 98.4% | -1 to +0 |
| Hispanic, Asian | 6,661 | 5,536 | -1,125 (-16.9%) | 98.8% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 1,959 | 882 | -1,077 (-55.0%) | 98.9% | +0 to +0 |
| Hispanic, Other race | 377,671 | 376,007 | -1,664 (-0.4%) | 94.0% | -7 to +4 |
| Hispanic, Two or more races | 359,286 | 357,050 | -2,236 (-0.6%) | 94.5% | -6 to +3 |
| Not Hispanic, White | 1,426,245 | 1,426,780 | +535 (+0.0%) | 84.9% | -16 to +18 |
| Not Hispanic, Black | 285,857 | 282,145 | -3,712 (-1.3%) | 95.6% | -6 to +2 |
| Not Hispanic, American Indian and Alaska Native | 18,446 | 17,228 | -1,218 (-6.6%) | 98.7% | +0 to +0 |
| Not Hispanic, Asian | 278,694 | 278,185 | -509 (-0.2%) | 97.4% | -3 to +2 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 21,438 | 20,336 | -1,102 (-5.1%) | 98.5% | +0 to +0 |
| Not Hispanic, Other race | 20,449 | 18,546 | -1,903 (-9.3%) | 98.2% | +0 to +0 |
| Not Hispanic, Two or more races | 189,914 | 188,731 | -1,183 (-0.6%) | 97.2% | -4 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 1,479,885 | 1,474,938 | -4,947 (-0.3%) | 87.8% | -20 to +3 |
| Workers 16 to 64 | 1,391,250 | 1,386,575 | -4,675 (-0.3%) | 87.9% | -20 to +4 |
| Workers 65 and over | 88,635 | 88,363 | -272 (-0.3%) | 99.6% | -1 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 1,211,142 | 1,209,813 | -1,329 (-0.1%) | 74.7% | -23 to +28 |
| Public transit | 33,180 | 31,240 | -1,940 (-5.8%) | 95.8% | -7 to +2 |
| Bicycle | 3,936 | 3,059 | -877 (-22.3%) | 98.3% | +0 to +0 |
| Walked | 22,642 | 20,090 | -2,552 (-11.3%) | 96.3% | -6 to +2 |
| Worked from home | 176,710 | 174,326 | -2,384 (-1.3%) | 93.0% | -10 to +6 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 2,123,304 | 2,113,555 | -9,749 (-0.5%) | 64.9% | -66 to +38 |
| Spanish | 600,083 | 594,691 | -5,392 (-0.9%) | 77.6% | -43 to +23 |
| French, Haitian, Cajun | 8,647 | 7,805 | -842 (-9.7%) | 98.6% | -1 to +0 |
| West Germanic | 8,878 | 8,247 | -631 (-7.1%) | 99.1% | -1 to +0 |
| Korean | 12,071 | 11,375 | -696 (-5.8%) | 99.0% | -1 to +0 |
| Chinese | 36,145 | 35,324 | -821 (-2.3%) | 98.5% | -2 to +1 |
| Tagalog | 89,729 | 88,256 | -1,473 (-1.6%) | 95.2% | -6 to +3 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 1,178,978 | 1,179,639 | +661 (+0.1%) | 74.4% | -31 to +32 |
| Widowed | 136,535 | 133,170 | -3,365 (-2.5%) | 92.2% | -14 to +5 |
| Divorced or separated | 389,200 | 384,881 | -4,319 (-1.1%) | 83.6% | -28 to +11 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 1,137,446 | 1,131,523 | -5,923 (-0.5%) | 73.3% | -44 to +30 |
| Associate's degree | 195,735 | 193,647 | -2,088 (-1.1%) | 89.8% | -13 to +9 |
| Bachelor's degree | 405,206 | 402,307 | -2,899 (-0.7%) | 86.1% | -17 to +11 |
| Graduate or professional degree | 194,257 | 191,995 | -2,262 (-1.2%) | 93.5% | -10 to +6 |
| Doctorate | 24,414 | 23,264 | -1,150 (-4.7%) | 97.9% | -4 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 30,427 | 28,410 | -2,017 (-6.6%) | 95.4% | -8 to +2 |
| College undergraduate | 128,988 | 125,579 | -3,409 (-2.6%) | 91.1% | -15 to +6 |
| Graduate or professional school | 36,596 | 34,708 | -1,888 (-5.2%) | 96.7% | -6 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
