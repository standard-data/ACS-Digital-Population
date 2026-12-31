<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Oregon: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_41_oregon.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 2,954 | 2,954 |
| Households | 1,718,422 | 1,718,423 |
| Population | 4,254,293 | 4,242,601 |

8 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Baker County | 7,952 | 16,838 | [41001_baker.md](41001_baker.md) |
| Benton County | 45,291 | 96,274 | [41003_benton.md](41003_benton.md) |
| Clackamas County | 168,295 | 422,224 | [41005_clackamas.md](41005_clackamas.md) |
| Clatsop County | 18,770 | 41,067 | [41007_clatsop.md](41007_clatsop.md) |
| Columbia County | 21,415 | 53,431 | [41009_columbia.md](41009_columbia.md) |
| Coos County | 30,120 | 64,921 | [41011_coos.md](41011_coos.md) |
| Crook County | 10,976 | 26,316 | [41013_crook.md](41013_crook.md) |
| Curry County | 11,423 | 23,395 | [41015_curry.md](41015_curry.md) |
| Deschutes County | 86,354 | 205,646 | [41017_deschutes.md](41017_deschutes.md) |
| Douglas County | 49,766 | 112,093 | [41019_douglas.md](41019_douglas.md) |
| Gilliam County | 912 | 1,972 | [41021_gilliam.md](41021_gilliam.md) |
| Grant County | 3,631 | 7,246 | [41023_grant.md](41023_grant.md) |
| Harney County | 3,333 | 7,483 | [41025_harney.md](41025_harney.md) |
| Hood River County | 9,834 | 23,848 | [41027_hood_river.md](41027_hood_river.md) |
| Jackson County | 96,317 | 222,211 | [41029_jackson.md](41029_jackson.md) |
| Jefferson County | 9,993 | 24,688 | [41031_jefferson.md](41031_jefferson.md) |
| Josephine County | 38,167 | 88,277 | [41033_josephine.md](41033_josephine.md) |
| Klamath County | 30,285 | 69,904 | [41035_klamath.md](41035_klamath.md) |
| Lake County | 4,068 | 8,270 | [41037_lake.md](41037_lake.md) |
| Lane County | 170,552 | 383,164 | [41039_lane.md](41039_lane.md) |
| Lincoln County | 23,712 | 50,925 | [41041_lincoln.md](41041_lincoln.md) |
| Linn County | 52,376 | 130,561 | [41043_linn.md](41043_linn.md) |
| Malheur County | 14,025 | 31,616 | [41045_malheur.md](41045_malheur.md) |
| Marion County | 138,043 | 347,497 | [41047_marion.md](41047_marion.md) |
| Morrow County | 4,392 | 12,247 | [41049_morrow.md](41049_morrow.md) |
| Multnomah County | 371,234 | 799,160 | [41051_multnomah.md](41051_multnomah.md) |
| Polk County | 35,138 | 89,337 | [41053_polk.md](41053_polk.md) |
| Sherman County | 808 | 1,938 | [41055_sherman.md](41055_sherman.md) |
| Tillamook County | 12,815 | 27,510 | [41057_tillamook.md](41057_tillamook.md) |
| Umatilla County | 32,683 | 79,432 | [41059_umatilla.md](41059_umatilla.md) |
| Union County | 11,406 | 26,044 | [41061_union.md](41061_union.md) |
| Wallowa County | 3,489 | 7,530 | [41063_wallowa.md](41063_wallowa.md) |
| Wasco County | 11,833 | 26,365 | [41065_wasco.md](41065_wasco.md) |
| Washington County | 243,585 | 603,114 | [41067_washington.md](41067_washington.md) |
| Wheeler County | 726 | 1,485 | [41069_wheeler.md](41069_wheeler.md) |
| Yamhill County | 45,448 | 108,572 | [41071_yamhill.md](41071_yamhill.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 1,718,422 | 1,718,423 | +1 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 1,819,167 | 1,819,167 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 39,044 | 39,044 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 35,267 | 35,266 | -1 (-0.0%) | 100.0% | +0 to +0 |
| College housing | 26,434 | 26,434 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 132,925 | 132,424 | -501 (-0.4%) | 98.4% | -1 to +0 |
| $15,000 to $29,999 | 158,809 | 158,589 | -220 (-0.1%) | 98.3% | -1 to +1 |
| $30,000 to $44,999 | 168,403 | 168,015 | -388 (-0.2%) | 98.3% | -1 to +1 |
| $45,000 to $59,999 | 166,550 | 166,554 | +4 (+0.0%) | 98.2% | -1 to +1 |
| $60,000 to $74,999 | 153,970 | 153,877 | -93 (-0.1%) | 98.3% | -1 to +1 |
| $75,000 to $99,999 | 227,611 | 227,911 | +300 (+0.1%) | 98.0% | +0 to +1 |
| $100,000 to $124,999 | 183,104 | 183,439 | +335 (+0.2%) | 98.5% | +0 to +1 |
| $125,000 to $149,999 | 134,709 | 134,701 | -8 (-0.0%) | 98.9% | +0 to +1 |
| $150,000 to $199,999 | 173,841 | 174,002 | +161 (+0.1%) | 98.4% | +0 to +1 |
| $200,000 or more | 218,500 | 218,911 | +411 (+0.2%) | 98.4% | +0 to +1 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 488,792 | 488,387 | -405 (-0.1%) | 75.7% | -15 to +14 |
| 2 people | 631,090 | 631,519 | +429 (+0.1%) | 87.1% | -6 to +7 |
| 3 people | 257,835 | 257,338 | -497 (-0.2%) | 91.6% | -5 to +4 |
| 4 or more people | 340,705 | 341,179 | +474 (+0.1%) | 79.4% | -11 to +14 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 467,734 | 467,360 | -374 (-0.1%) | 97.5% | -2 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 121,787 | 119,214 | -2,573 (-2.1%) | 94.8% | -4 to +2 |
| 1 vehicle | 546,905 | 546,506 | -399 (-0.1%) | 84.9% | -10 to +9 |
| 2 vehicles | 634,711 | 637,094 | +2,383 (+0.4%) | 85.6% | -6 to +12 |
| 3 vehicles | 270,319 | 271,095 | +776 (+0.3%) | 89.0% | -4 to +8 |
| 4 or more vehicles | 144,700 | 144,514 | -186 (-0.1%) | 90.3% | -5 to +6 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 1,087,983 | 1,085,737 | -2,246 (-0.2%) | 89.5% | -9 to +3 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 4,254,293 | 4,242,601 | -11,692 (-0.3%) | 77.1% | -36 to +18 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 438,298 | 436,235 | -2,063 (-0.5%) | 94.0% | -6 to +5 |
| 10 to 19 | 510,284 | 510,018 | -266 (-0.1%) | 94.1% | -5 to +6 |
| 20 to 24 | 260,929 | 259,414 | -1,515 (-0.6%) | 97.2% | -3 to +2 |
| 25 to 29 | 284,185 | 282,767 | -1,418 (-0.5%) | 98.0% | -3 to +2 |
| 30 to 39 | 611,143 | 609,807 | -1,336 (-0.2%) | 95.9% | -5 to +4 |
| 40 to 49 | 560,367 | 559,374 | -993 (-0.2%) | 96.7% | -5 to +3 |
| 50 to 59 | 508,399 | 506,558 | -1,841 (-0.4%) | 96.9% | -5 to +3 |
| 60 to 69 | 528,637 | 527,330 | -1,307 (-0.2%) | 97.8% | -4 to +3 |
| 70 to 79 | 378,091 | 377,500 | -591 (-0.2%) | 98.8% | -3 to +2 |
| 80 and over | 173,960 | 173,598 | -362 (-0.2%) | 99.4% | -1 to +1 |
| 18 and over | 3,407,271 | 3,396,668 | -10,603 (-0.3%) | 76.1% | -35 to +16 |
| 21 and over | 3,255,637 | 3,245,861 | -9,776 (-0.3%) | 77.8% | -27 to +16 |
| 62 and over | 972,716 | 970,325 | -2,391 (-0.2%) | 95.9% | -7 to +3 |
| 67 and over | 705,592 | 704,293 | -1,299 (-0.2%) | 97.9% | -4 to +2 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 2,121,199 | 2,114,137 | -7,062 (-0.3%) | 86.6% | -20 to +10 |
| Female | 2,133,094 | 2,128,464 | -4,630 (-0.2%) | 86.2% | -17 to +11 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 136,602 | 133,684 | -2,918 (-2.1%) | 98.1% | -1 to +1 |
| Hispanic, Black | 4,567 | 3,071 | -1,496 (-32.8%) | 98.8% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 21,377 | 19,222 | -2,155 (-10.1%) | 98.5% | +0 to +0 |
| Hispanic, Asian | 3,442 | 2,344 | -1,098 (-31.9%) | 99.0% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 959 | 510 | -449 (-46.8%) | 99.6% | +0 to +0 |
| Hispanic, Other race | 195,619 | 192,845 | -2,774 (-1.4%) | 97.5% | -2 to +1 |
| Hispanic, Two or more races | 262,032 | 260,384 | -1,648 (-0.6%) | 97.0% | -2 to +2 |
| Not Hispanic, White | 3,035,984 | 3,042,376 | +6,392 (+0.2%) | 81.0% | -12 to +28 |
| Not Hispanic, Black | 77,886 | 76,415 | -1,471 (-1.9%) | 98.7% | -1 to +1 |
| Not Hispanic, American Indian and Alaska Native | 26,490 | 25,066 | -1,424 (-5.4%) | 99.5% | +0 to +1 |
| Not Hispanic, Asian | 188,665 | 189,021 | +356 (+0.2%) | 98.5% | -1 to +2 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 16,168 | 14,069 | -2,099 (-13.0%) | 98.5% | +0 to +0 |
| Not Hispanic, Other race | 23,528 | 22,431 | -1,097 (-4.7%) | 99.4% | +0 to +0 |
| Not Hispanic, Two or more races | 260,974 | 261,163 | +189 (+0.1%) | 98.2% | -1 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 2,025,499 | 2,021,378 | -4,121 (-0.2%) | 92.9% | -12 to +4 |
| Workers 16 to 64 | 1,896,848 | 1,892,980 | -3,868 (-0.2%) | 92.9% | -11 to +4 |
| Workers 65 and over | 128,651 | 128,398 | -253 (-0.2%) | 99.7% | -1 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 1,480,545 | 1,480,445 | -100 (-0.0%) | 85.8% | -13 to +19 |
| Public transit | 44,793 | 43,423 | -1,370 (-3.1%) | 97.7% | -1 to +1 |
| Bicycle | 26,531 | 25,316 | -1,215 (-4.6%) | 98.7% | -1 to +0 |
| Walked | 66,707 | 63,601 | -3,106 (-4.7%) | 97.0% | -3 to +1 |
| Worked from home | 384,471 | 382,670 | -1,801 (-0.5%) | 94.3% | -7 to +6 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 3,430,249 | 3,430,933 | +684 (+0.0%) | 67.5% | -37 to +40 |
| Spanish | 365,276 | 357,644 | -7,632 (-2.1%) | 89.4% | -20 to +7 |
| French, Haitian, Cajun | 12,347 | 11,219 | -1,128 (-9.1%) | 99.2% | -1 to +0 |
| West Germanic | 15,745 | 14,910 | -835 (-5.3%) | 99.3% | -0 to +0 |
| Korean | 10,324 | 9,595 | -729 (-7.1%) | 99.3% | +0 to +0 |
| Chinese | 30,482 | 29,170 | -1,312 (-4.3%) | 98.6% | -1 to +0 |
| Tagalog | 10,989 | 10,022 | -967 (-8.8%) | 98.9% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 1,721,387 | 1,719,466 | -1,921 (-0.1%) | 82.1% | -25 to +21 |
| Widowed | 183,035 | 181,246 | -1,789 (-1.0%) | 95.6% | -6 to +3 |
| Divorced or separated | 493,330 | 489,499 | -3,831 (-0.8%) | 90.1% | -14 to +7 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 1,398,358 | 1,394,810 | -3,548 (-0.3%) | 84.3% | -22 to +18 |
| Associate's degree | 277,517 | 275,262 | -2,255 (-0.8%) | 93.9% | -8 to +5 |
| Bachelor's degree | 690,053 | 689,415 | -638 (-0.1%) | 89.8% | -11 to +11 |
| Graduate or professional degree | 373,269 | 371,522 | -1,747 (-0.5%) | 94.5% | -7 to +5 |
| Doctorate | 57,364 | 56,354 | -1,010 (-1.8%) | 99.0% | -2 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 49,491 | 46,009 | -3,482 (-7.0%) | 96.3% | -5 to +1 |
| College undergraduate | 193,873 | 189,223 | -4,650 (-2.4%) | 93.2% | -9 to +4 |
| Graduate or professional school | 49,237 | 47,359 | -1,878 (-3.8%) | 97.9% | -2 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
