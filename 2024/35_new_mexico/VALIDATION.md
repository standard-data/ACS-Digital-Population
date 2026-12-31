<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# New Mexico: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_35_new_mexico.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 1,600 | 1,600 |
| Households | 837,414 | 837,414 |
| Population | 2,120,246 | 2,087,049 |

21 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Bernalillo County | 296,290 | 667,334 | [35001_bernalillo.md](35001_bernalillo.md) |
| Catron County | 2,001 | 3,637 | [35003_catron.md](35003_catron.md) |
| Chaves County | 25,978 | 63,520 | [35005_chaves.md](35005_chaves.md) |
| Cibola County | 10,002 | 24,573 | [35006_cibola.md](35006_cibola.md) |
| Colfax County | 6,036 | 12,192 | [35007_colfax.md](35007_colfax.md) |
| Curry County | 19,592 | 47,074 | [35009_curry.md](35009_curry.md) |
| De Baca County | 834 | 1,617 | [35011_de_baca.md](35011_de_baca.md) |
| Doña Ana County | 90,291 | 221,210 | [35013_dona_ana.md](35013_dona_ana.md) |
| Eddy County | 24,676 | 60,617 | [35015_eddy.md](35015_eddy.md) |
| Grant County | 12,045 | 26,668 | [35017_grant.md](35017_grant.md) |
| Guadalupe County | 1,923 | 4,357 | [35019_guadalupe.md](35019_guadalupe.md) |
| Harding County | 286 | 731 | [35021_harding.md](35021_harding.md) |
| Hidalgo County | 1,542 | 3,992 | [35023_hidalgo.md](35023_hidalgo.md) |
| Lea County | 26,842 | 71,974 | [35025_lea.md](35025_lea.md) |
| Lincoln County | 10,168 | 20,400 | [35027_lincoln.md](35027_lincoln.md) |
| Los Alamos County | 8,338 | 19,185 | [35028_los_alamos.md](35028_los_alamos.md) |
| Luna County | 9,722 | 24,812 | [35029_luna.md](35029_luna.md) |
| McKinley County | 22,416 | 69,311 | [35031_mckinley.md](35031_mckinley.md) |
| Mora County | 1,979 | 4,314 | [35033_mora.md](35033_mora.md) |
| Otero County | 27,948 | 65,250 | [35035_otero.md](35035_otero.md) |
| Quay County | 4,469 | 8,774 | [35037_quay.md](35037_quay.md) |
| Rio Arriba County | 16,026 | 39,102 | [35039_rio_arriba.md](35039_rio_arriba.md) |
| Roosevelt County | 8,497 | 18,871 | [35041_roosevelt.md](35041_roosevelt.md) |
| Sandoval County | 57,789 | 151,543 | [35043_sandoval.md](35043_sandoval.md) |
| San Juan County | 43,236 | 118,992 | [35045_san_juan.md](35045_san_juan.md) |
| San Miguel County | 13,062 | 26,627 | [35047_san_miguel.md](35047_san_miguel.md) |
| Santa Fe County | 73,412 | 155,363 | [35049_santa_fe.md](35049_santa_fe.md) |
| Sierra County | 5,671 | 10,968 | [35051_sierra.md](35051_sierra.md) |
| Socorro County | 6,004 | 13,804 | [35053_socorro.md](35053_socorro.md) |
| Taos County | 15,904 | 33,621 | [35055_taos.md](35055_taos.md) |
| Torrance County | 6,155 | 15,208 | [35057_torrance.md](35057_torrance.md) |
| Union County | 1,908 | 3,996 | [35059_union.md](35059_union.md) |
| Valencia County | 29,417 | 77,412 | [35061_valencia.md](35061_valencia.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 837,414 | 837,414 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 880,459 | 880,459 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 22,459 | 22,459 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 11,019 | 11,019 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 9,567 | 9,567 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 98,075 | 96,980 | -1,095 (-1.1%) | 91.8% | -6 to +3 |
| $15,000 to $29,999 | 105,946 | 105,540 | -406 (-0.4%) | 91.4% | -5 to +4 |
| $30,000 to $44,999 | 99,283 | 99,117 | -166 (-0.2%) | 92.7% | -3 to +4 |
| $45,000 to $59,999 | 91,059 | 90,961 | -98 (-0.1%) | 94.1% | -2 to +4 |
| $60,000 to $74,999 | 81,069 | 81,259 | +190 (+0.2%) | 95.2% | -1 to +3 |
| $75,000 to $99,999 | 103,580 | 104,226 | +646 (+0.6%) | 92.9% | -2 to +5 |
| $100,000 to $124,999 | 75,772 | 76,138 | +366 (+0.5%) | 93.9% | -2 to +4 |
| $125,000 to $149,999 | 53,743 | 53,805 | +62 (+0.1%) | 95.6% | -2 to +3 |
| $150,000 to $199,999 | 63,464 | 63,802 | +338 (+0.5%) | 94.5% | -1 to +3 |
| $200,000 or more | 65,423 | 65,586 | +163 (+0.2%) | 96.2% | -1 to +2 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 271,261 | 263,411 | -7,850 (-2.9%) | 53.9% | -38 to +17 |
| 2 people | 286,979 | 287,316 | +337 (+0.1%) | 74.3% | -12 to +14 |
| 3 people | 115,508 | 116,370 | +862 (+0.7%) | 81.2% | -9 to +11 |
| 4 or more people | 163,666 | 170,317 | +6,651 (+4.1%) | 59.8% | -13 to +32 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 230,089 | 230,017 | -72 (-0.0%) | 91.8% | -4 to +5 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 47,210 | 44,946 | -2,264 (-4.8%) | 87.5% | -11 to +4 |
| 1 vehicle | 278,412 | 276,066 | -2,346 (-0.8%) | 65.5% | -28 to +20 |
| 2 vehicles | 301,177 | 303,620 | +2,443 (+0.8%) | 65.2% | -21 to +26 |
| 3 vehicles | 134,745 | 135,530 | +785 (+0.6%) | 70.7% | -20 to +18 |
| 4 or more vehicles | 75,870 | 77,252 | +1,382 (+1.8%) | 76.4% | -11 to +17 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 585,937 | 582,630 | -3,307 (-0.6%) | 71.8% | -28 to +14 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 2,120,246 | 2,087,049 | -33,197 (-1.6%) | 55.3% | -115 to +19 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 233,618 | 227,282 | -6,336 (-2.7%) | 84.1% | -31 to +10 |
| 10 to 19 | 283,734 | 278,134 | -5,600 (-2.0%) | 83.0% | -29 to +13 |
| 20 to 24 | 141,456 | 138,694 | -2,762 (-2.0%) | 91.6% | -16 to +5 |
| 25 to 29 | 137,256 | 133,601 | -3,655 (-2.7%) | 91.6% | -15 to +4 |
| 30 to 39 | 279,718 | 276,425 | -3,293 (-1.2%) | 86.8% | -19 to +9 |
| 40 to 49 | 251,689 | 248,434 | -3,255 (-1.3%) | 88.7% | -18 to +7 |
| 50 to 59 | 243,040 | 240,228 | -2,812 (-1.2%) | 89.5% | -16 to +6 |
| 60 to 69 | 271,513 | 268,249 | -3,264 (-1.2%) | 89.6% | -16 to +6 |
| 70 to 79 | 187,616 | 186,145 | -1,471 (-0.8%) | 94.6% | -8 to +4 |
| 80 and over | 90,606 | 89,857 | -749 (-0.8%) | 97.5% | -4 to +2 |
| 18 and over | 1,659,105 | 1,635,860 | -23,245 (-1.4%) | 55.2% | -84 to +21 |
| 21 and over | 1,574,857 | 1,553,923 | -20,934 (-1.3%) | 56.7% | -76 to +22 |
| 62 and over | 493,061 | 489,498 | -3,563 (-0.7%) | 86.6% | -19 to +9 |
| 67 and over | 353,847 | 351,037 | -2,810 (-0.8%) | 92.1% | -12 to +5 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 1,053,635 | 1,037,443 | -16,192 (-1.5%) | 68.4% | -62 to +15 |
| Female | 1,066,611 | 1,049,606 | -17,005 (-1.6%) | 68.8% | -66 to +13 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 250,152 | 245,975 | -4,177 (-1.7%) | 90.2% | -16 to +6 |
| Hispanic, Black | 6,200 | 5,105 | -1,095 (-17.7%) | 98.0% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 22,077 | 20,404 | -1,673 (-7.6%) | 97.8% | -2 to +1 |
| Hispanic, Asian | 2,518 | 1,389 | -1,129 (-44.8%) | 98.9% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 630 | 293 | -337 (-53.5%) | 99.2% | +0 to +0 |
| Hispanic, Other race | 264,802 | 261,846 | -2,956 (-1.1%) | 90.5% | -12 to +8 |
| Hispanic, Two or more races | 480,235 | 473,127 | -7,108 (-1.5%) | 82.4% | -34 to +12 |
| Not Hispanic, White | 762,421 | 761,028 | -1,393 (-0.2%) | 76.9% | -28 to +22 |
| Not Hispanic, Black | 38,573 | 36,500 | -2,073 (-5.4%) | 96.2% | -4 to +1 |
| Not Hispanic, American Indian and Alaska Native | 179,996 | 173,528 | -6,468 (-3.6%) | 93.1% | -7 to +2 |
| Not Hispanic, Asian | 34,610 | 33,152 | -1,458 (-4.2%) | 97.0% | -2 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 1,241 | 902 | -339 (-27.3%) | 99.3% | +0 to +0 |
| Not Hispanic, Other race | 10,434 | 9,169 | -1,265 (-12.1%) | 98.6% | +0 to +0 |
| Not Hispanic, Two or more races | 66,357 | 64,631 | -1,726 (-2.6%) | 96.0% | -5 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 916,223 | 909,379 | -6,844 (-0.7%) | 80.0% | -35 to +9 |
| Workers 16 to 64 | 849,417 | 842,948 | -6,469 (-0.8%) | 79.8% | -35 to +10 |
| Workers 65 and over | 66,806 | 66,431 | -375 (-0.6%) | 98.6% | -2 to +2 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 766,594 | 764,337 | -2,257 (-0.3%) | 68.9% | -38 to +38 |
| Public transit | 5,059 | 4,110 | -949 (-18.8%) | 97.9% | -1 to +1 |
| Bicycle | 4,624 | 3,691 | -933 (-20.2%) | 97.8% | -1 to +1 |
| Walked | 17,462 | 15,875 | -1,587 (-9.1%) | 95.6% | -6 to +2 |
| Worked from home | 111,722 | 108,987 | -2,735 (-2.4%) | 86.2% | -20 to +11 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 1,379,762 | 1,365,766 | -13,996 (-1.0%) | 47.2% | -107 to +67 |
| Spanish | 491,462 | 483,761 | -7,701 (-1.6%) | 65.0% | -65 to +41 |
| French, Haitian, Cajun | 3,922 | 3,301 | -621 (-15.8%) | 98.4% | -1 to +0 |
| West Germanic | 6,638 | 5,453 | -1,185 (-17.9%) | 98.5% | -1 to +1 |
| Korean | 2,138 | 1,711 | -427 (-20.0%) | 99.1% | +0 to +0 |
| Chinese | 4,441 | 3,877 | -564 (-12.7%) | 98.7% | +0 to +0 |
| Tagalog | 6,181 | 4,783 | -1,398 (-22.6%) | 97.4% | -2 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 745,358 | 747,950 | +2,592 (+0.3%) | 61.3% | -49 to +61 |
| Widowed | 102,592 | 99,034 | -3,558 (-3.5%) | 86.1% | -20 to +9 |
| Divorced or separated | 256,900 | 250,501 | -6,399 (-2.5%) | 74.3% | -41 to +19 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 699,870 | 692,556 | -7,314 (-1.0%) | 63.4% | -62 to +40 |
| Associate's degree | 133,969 | 129,792 | -4,177 (-3.1%) | 82.0% | -28 to +13 |
| Bachelor's degree | 249,206 | 244,791 | -4,415 (-1.8%) | 78.5% | -31 to +17 |
| Graduate or professional degree | 172,217 | 168,807 | -3,410 (-2.0%) | 84.4% | -21 to +11 |
| Doctorate | 31,306 | 29,979 | -1,327 (-4.2%) | 95.7% | -6 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 23,901 | 20,745 | -3,156 (-13.2%) | 91.5% | -14 to +5 |
| College undergraduate | 103,026 | 97,749 | -5,277 (-5.1%) | 84.1% | -33 to +11 |
| Graduate or professional school | 29,864 | 27,530 | -2,334 (-7.8%) | 93.6% | -11 to +3 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
