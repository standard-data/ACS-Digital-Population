<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Utah: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_49_utah.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 2,007 | 2,007 |
| Households | 1,124,822 | 1,124,820 |
| Population | 3,392,331 | 3,381,265 |

9 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Beaver County | 2,869 | 7,291 | [49001_beaver.md](49001_beaver.md) |
| Box Elder County | 19,921 | 61,190 | [49003_box_elder.md](49003_box_elder.md) |
| Cache County | 48,950 | 139,765 | [49005_cache.md](49005_cache.md) |
| Carbon County | 8,525 | 20,548 | [49007_carbon.md](49007_carbon.md) |
| Daggett County | 353 | 782 | [49009_daggett.md](49009_daggett.md) |
| Davis County | 118,430 | 370,013 | [49011_davis.md](49011_davis.md) |
| Duchesne County | 7,151 | 20,185 | [49013_duchesne.md](49013_duchesne.md) |
| Emery County | 3,544 | 10,055 | [49015_emery.md](49015_emery.md) |
| Garfield County | 2,328 | 5,217 | [49017_garfield.md](49017_garfield.md) |
| Grand County | 4,713 | 9,850 | [49019_grand.md](49019_grand.md) |
| Iron County | 21,358 | 61,843 | [49021_iron.md](49021_iron.md) |
| Juab County | 4,018 | 12,574 | [49023_juab.md](49023_juab.md) |
| Kane County | 3,748 | 8,115 | [49025_kane.md](49025_kane.md) |
| Millard County | 4,531 | 13,248 | [49027_millard.md](49027_millard.md) |
| Morgan County | 3,804 | 12,778 | [49029_morgan.md](49029_morgan.md) |
| Piute County | 562 | 1,647 | [49031_piute.md](49031_piute.md) |
| Rich County | 951 | 2,631 | [49033_rich.md](49033_rich.md) |
| Salt Lake County | 442,707 | 1,190,145 | [49035_salt_lake.md](49035_salt_lake.md) |
| San Juan County | 4,956 | 14,058 | [49037_san_juan.md](49037_san_juan.md) |
| Sanpete County | 11,592 | 29,687 | [49039_sanpete.md](49039_sanpete.md) |
| Sevier County | 7,923 | 22,084 | [49041_sevier.md](49041_sevier.md) |
| Summit County | 15,915 | 42,843 | [49043_summit.md](49043_summit.md) |
| Tooele County | 24,336 | 79,109 | [49045_tooele.md](49045_tooele.md) |
| Uintah County | 12,488 | 36,957 | [49047_uintah.md](49047_uintah.md) |
| Utah County | 219,300 | 704,321 | [49049_utah.md](49049_utah.md) |
| Wasatch County | 13,105 | 36,671 | [49051_wasatch.md](49051_wasatch.md) |
| Washington County | 72,508 | 195,893 | [49053_washington.md](49053_washington.md) |
| Wayne County | 1,179 | 2,644 | [49055_wayne.md](49055_wayne.md) |
| Weber County | 97,528 | 269,121 | [49057_weber.md](49057_weber.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 1,124,822 | 1,124,820 | -2 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 1,179,293 | 1,179,293 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 20,205 | 20,205 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 12,196 | 12,198 | +2 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 22,070 | 22,070 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 56,818 | 56,486 | -332 (-0.6%) | 98.6% | -1 to +0 |
| $15,000 to $29,999 | 70,794 | 70,460 | -334 (-0.5%) | 98.4% | -1 to +0 |
| $30,000 to $44,999 | 95,759 | 95,494 | -265 (-0.3%) | 97.8% | -1 to +1 |
| $45,000 to $59,999 | 103,266 | 103,129 | -137 (-0.1%) | 97.5% | -1 to +1 |
| $60,000 to $74,999 | 105,215 | 105,045 | -170 (-0.2%) | 97.5% | -1 to +1 |
| $75,000 to $99,999 | 159,514 | 159,807 | +293 (+0.2%) | 97.3% | -1 to +2 |
| $100,000 to $124,999 | 136,104 | 136,415 | +311 (+0.2%) | 98.0% | +0 to +1 |
| $125,000 to $149,999 | 107,143 | 107,058 | -85 (-0.1%) | 98.4% | +0 to +1 |
| $150,000 to $199,999 | 133,801 | 134,083 | +282 (+0.2%) | 98.2% | +0 to +1 |
| $200,000 or more | 156,408 | 156,843 | +435 (+0.3%) | 98.4% | +0 to +1 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 229,564 | 227,900 | -1,664 (-0.7%) | 86.9% | -9 to +4 |
| 2 people | 355,858 | 355,499 | -359 (-0.1%) | 91.6% | -5 to +4 |
| 3 people | 175,605 | 175,468 | -137 (-0.1%) | 95.8% | -2 to +2 |
| 4 or more people | 363,795 | 365,953 | +2,158 (+0.6%) | 85.8% | -4 to +12 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 424,852 | 424,844 | -8 (-0.0%) | 97.7% | -1 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 45,734 | 44,291 | -1,443 (-3.2%) | 95.3% | -4 to +1 |
| 1 vehicle | 270,782 | 270,026 | -756 (-0.3%) | 88.0% | -9 to +6 |
| 2 vehicles | 437,647 | 439,166 | +1,519 (+0.3%) | 86.5% | -6 to +11 |
| 3 vehicles | 222,685 | 222,941 | +256 (+0.1%) | 89.0% | -4 to +7 |
| 4 or more vehicles | 147,974 | 148,396 | +422 (+0.3%) | 90.5% | -4 to +6 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 790,144 | 788,713 | -1,431 (-0.2%) | 89.5% | -9 to +3 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 3,392,331 | 3,381,265 | -11,066 (-0.3%) | 84.8% | -36 to +5 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 496,493 | 494,006 | -2,487 (-0.5%) | 95.0% | -7 to +3 |
| 10 to 19 | 553,649 | 551,583 | -2,066 (-0.4%) | 94.9% | -6 to +4 |
| 20 to 24 | 287,296 | 286,271 | -1,025 (-0.4%) | 96.4% | -3 to +2 |
| 25 to 29 | 261,485 | 260,798 | -687 (-0.3%) | 97.3% | -3 to +2 |
| 30 to 39 | 476,900 | 475,430 | -1,470 (-0.3%) | 95.9% | -5 to +3 |
| 40 to 49 | 432,007 | 431,165 | -842 (-0.2%) | 96.6% | -5 to +2 |
| 50 to 59 | 327,481 | 326,344 | -1,137 (-0.3%) | 97.7% | -4 to +2 |
| 60 to 69 | 292,159 | 291,668 | -491 (-0.2%) | 98.5% | -3 to +2 |
| 70 to 79 | 180,689 | 180,221 | -468 (-0.3%) | 99.2% | -2 to +1 |
| 80 and over | 84,172 | 83,779 | -393 (-0.5%) | 99.6% | -1 to +1 |
| 18 and over | 2,449,342 | 2,442,626 | -6,716 (-0.3%) | 83.0% | -31 to +9 |
| 21 and over | 2,289,421 | 2,282,183 | -7,238 (-0.3%) | 83.7% | -27 to +7 |
| 62 and over | 493,560 | 492,302 | -1,258 (-0.3%) | 97.1% | -5 to +1 |
| 67 and over | 345,199 | 344,220 | -979 (-0.3%) | 97.9% | -4 to +1 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 1,718,482 | 1,714,270 | -4,212 (-0.2%) | 90.3% | -17 to +4 |
| Female | 1,673,849 | 1,666,995 | -6,854 (-0.4%) | 89.4% | -20 to +4 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 136,287 | 133,822 | -2,465 (-1.8%) | 97.7% | -2 to +1 |
| Hispanic, Black | 3,240 | 2,028 | -1,212 (-37.4%) | 98.9% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 13,260 | 11,989 | -1,271 (-9.6%) | 98.6% | +0 to +0 |
| Hispanic, Asian | 1,889 | 1,412 | -477 (-25.3%) | 99.1% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 1,250 | 579 | -671 (-53.7%) | 99.5% | +0 to +0 |
| Hispanic, Other race | 189,596 | 187,021 | -2,575 (-1.4%) | 96.9% | -1 to +1 |
| Hispanic, Two or more races | 194,098 | 193,718 | -380 (-0.2%) | 97.9% | -2 to +2 |
| Not Hispanic, White | 2,535,062 | 2,539,387 | +4,325 (+0.2%) | 86.9% | -9 to +26 |
| Not Hispanic, Black | 36,249 | 35,396 | -853 (-2.4%) | 98.4% | +0 to +1 |
| Not Hispanic, American Indian and Alaska Native | 20,975 | 20,022 | -953 (-4.5%) | 99.1% | +0 to +0 |
| Not Hispanic, Asian | 81,061 | 80,678 | -383 (-0.5%) | 98.4% | -1 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 30,493 | 28,369 | -2,124 (-7.0%) | 98.3% | +0 to +0 |
| Not Hispanic, Other race | 14,245 | 12,905 | -1,340 (-9.4%) | 98.8% | +0 to +0 |
| Not Hispanic, Two or more races | 134,626 | 133,939 | -687 (-0.5%) | 98.2% | -1 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 1,689,998 | 1,686,948 | -3,050 (-0.2%) | 92.7% | -12 to +3 |
| Workers 16 to 64 | 1,611,479 | 1,608,573 | -2,906 (-0.2%) | 92.6% | -12 to +4 |
| Workers 65 and over | 78,519 | 78,375 | -144 (-0.2%) | 99.9% | -1 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 1,309,352 | 1,310,027 | +675 (+0.1%) | 85.8% | -12 to +20 |
| Public transit | 26,615 | 25,355 | -1,260 (-4.7%) | 98.0% | -1 to +1 |
| Bicycle | 8,669 | 7,860 | -809 (-9.3%) | 99.1% | +0 to +0 |
| Walked | 33,889 | 32,398 | -1,491 (-4.4%) | 96.9% | -3 to +1 |
| Worked from home | 297,541 | 295,084 | -2,457 (-0.8%) | 92.7% | -8 to +7 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 2,653,804 | 2,654,690 | +886 (+0.0%) | 73.1% | -35 to +37 |
| Spanish | 345,046 | 338,866 | -6,180 (-1.8%) | 89.6% | -17 to +8 |
| French, Haitian, Cajun | 8,715 | 7,726 | -989 (-11.3%) | 98.5% | -1 to +0 |
| West Germanic | 10,237 | 9,668 | -569 (-5.6%) | 99.1% | -1 to +0 |
| Korean | 4,918 | 4,344 | -574 (-11.7%) | 99.2% | +0 to +0 |
| Chinese | 16,795 | 15,695 | -1,100 (-6.5%) | 98.2% | -1 to +0 |
| Tagalog | 7,542 | 6,205 | -1,337 (-17.7%) | 98.6% | -1 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 1,433,016 | 1,432,119 | -897 (-0.1%) | 82.0% | -23 to +23 |
| Widowed | 92,673 | 91,091 | -1,582 (-1.7%) | 96.4% | -5 to +2 |
| Divorced or separated | 259,682 | 256,878 | -2,804 (-1.1%) | 91.1% | -13 to +6 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 940,958 | 940,012 | -946 (-0.1%) | 84.8% | -20 to +18 |
| Associate's degree | 203,181 | 201,569 | -1,612 (-0.8%) | 94.3% | -8 to +4 |
| Bachelor's degree | 506,580 | 504,665 | -1,915 (-0.4%) | 89.2% | -11 to +11 |
| Graduate or professional degree | 234,969 | 233,093 | -1,876 (-0.8%) | 94.5% | -6 to +4 |
| Doctorate | 32,752 | 32,211 | -541 (-1.7%) | 98.6% | -1 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 56,332 | 54,663 | -1,669 (-3.0%) | 96.5% | -5 to +1 |
| College undergraduate | 229,778 | 225,240 | -4,538 (-2.0%) | 91.4% | -12 to +6 |
| Graduate or professional school | 44,324 | 43,303 | -1,021 (-2.3%) | 97.2% | -3 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
