<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Wyoming: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_56_wyoming.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 456 | 456 |
| Households | 243,318 | 243,318 |
| Population | 582,397 | 581,914 |

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Albany County | 19,742 | 38,650 | [56001_albany.md](56001_albany.md) |
| Big Horn County | 4,722 | 11,779 | [56003_big_horn.md](56003_big_horn.md) |
| Campbell County | 18,540 | 47,011 | [56005_campbell.md](56005_campbell.md) |
| Carbon County | 6,702 | 14,510 | [56007_carbon.md](56007_carbon.md) |
| Converse County | 5,858 | 13,798 | [56009_converse.md](56009_converse.md) |
| Crook County | 2,952 | 7,428 | [56011_crook.md](56011_crook.md) |
| Fremont County | 16,012 | 39,016 | [56013_fremont.md](56013_fremont.md) |
| Goshen County | 6,163 | 12,606 | [56015_goshen.md](56015_goshen.md) |
| Hot Springs County | 2,232 | 4,725 | [56017_hot_springs.md](56017_hot_springs.md) |
| Johnson County | 4,072 | 8,685 | [56019_johnson.md](56019_johnson.md) |
| Laramie County | 44,698 | 101,014 | [56021_laramie.md](56021_laramie.md) |
| Lincoln County | 8,410 | 20,398 | [56023_lincoln.md](56023_lincoln.md) |
| Natrona County | 35,226 | 79,895 | [56025_natrona.md](56025_natrona.md) |
| Niobrara County | 1,402 | 2,384 | [56027_niobrara.md](56027_niobrara.md) |
| Park County | 14,361 | 30,479 | [56029_park.md](56029_park.md) |
| Platte County | 3,954 | 8,515 | [56031_platte.md](56031_platte.md) |
| Sheridan County | 14,720 | 31,881 | [56033_sheridan.md](56033_sheridan.md) |
| Sublette County | 3,746 | 8,756 | [56035_sublette.md](56035_sublette.md) |
| Sweetwater County | 18,041 | 41,530 | [56037_sweetwater.md](56037_sweetwater.md) |
| Teton County | 10,722 | 23,788 | [56039_teton.md](56039_teton.md) |
| Uinta County | 7,921 | 20,555 | [56041_uinta.md](56041_uinta.md) |
| Washakie County | 3,554 | 7,704 | [56043_washakie.md](56043_washakie.md) |
| Weston County | 3,224 | 6,807 | [56045_weston.md](56045_weston.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 243,318 | 243,318 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 256,974 | 256,974 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 6,362 | 6,362 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 2,291 | 2,292 | +1 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 5,003 | 5,002 | -1 (-0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 18,454 | 18,449 | -5 (-0.0%) | 98.2% | -1 to +1 |
| $15,000 to $29,999 | 25,051 | 25,059 | +8 (+0.0%) | 98.2% | -1 to +1 |
| $30,000 to $44,999 | 27,033 | 27,021 | -12 (-0.0%) | 98.9% | -1 to +1 |
| $45,000 to $59,999 | 24,764 | 24,771 | +7 (+0.0%) | 98.9% | -1 to +1 |
| $60,000 to $74,999 | 24,509 | 24,549 | +40 (+0.2%) | 99.1% | +0 to +1 |
| $75,000 to $99,999 | 33,446 | 33,529 | +83 (+0.2%) | 97.1% | -1 to +1 |
| $100,000 to $124,999 | 26,700 | 26,674 | -26 (-0.1%) | 99.1% | +0 to +1 |
| $125,000 to $149,999 | 19,356 | 19,342 | -14 (-0.1%) | 98.7% | +0 to +1 |
| $150,000 to $199,999 | 23,223 | 23,253 | +30 (+0.1%) | 97.8% | -1 to +1 |
| $200,000 or more | 20,782 | 20,671 | -111 (-0.5%) | 97.6% | -1 to +1 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 76,502 | 77,192 | +690 (+0.9%) | 66.0% | -16 to +24 |
| 2 people | 87,114 | 87,414 | +300 (+0.3%) | 86.6% | -5 to +9 |
| 3 people | 33,980 | 33,562 | -418 (-1.2%) | 87.1% | -10 to +5 |
| 4 or more people | 45,722 | 45,150 | -572 (-1.3%) | 71.1% | -21 to +13 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 68,158 | 68,033 | -125 (-0.2%) | 96.7% | -2 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 9,923 | 9,726 | -197 (-2.0%) | 96.1% | -3 to +2 |
| 1 vehicle | 67,172 | 67,122 | -50 (-0.1%) | 83.3% | -8 to +11 |
| 2 vehicles | 84,386 | 84,817 | +431 (+0.5%) | 86.2% | -5 to +12 |
| 3 vehicles | 48,723 | 48,700 | -23 (-0.0%) | 87.5% | -6 to +7 |
| 4 or more vehicles | 33,114 | 32,953 | -161 (-0.5%) | 88.6% | -6 to +5 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 174,619 | 174,397 | -222 (-0.1%) | 89.5% | -6 to +5 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 582,397 | 581,914 | -483 (-0.1%) | 70.0% | -35 to +35 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 67,496 | 67,825 | +329 (+0.5%) | 93.2% | -4 to +9 |
| 10 to 19 | 79,193 | 79,068 | -125 (-0.2%) | 92.1% | -7 to +9 |
| 20 to 24 | 36,923 | 36,989 | +66 (+0.2%) | 96.7% | -3 to +3 |
| 25 to 29 | 35,365 | 35,137 | -228 (-0.6%) | 97.8% | -3 to +2 |
| 30 to 39 | 79,082 | 79,051 | -31 (-0.0%) | 95.6% | -6 to +6 |
| 40 to 49 | 70,504 | 70,512 | +8 (+0.0%) | 96.5% | -4 to +5 |
| 50 to 59 | 67,080 | 66,850 | -230 (-0.3%) | 97.6% | -6 to +4 |
| 60 to 69 | 75,979 | 75,857 | -122 (-0.2%) | 96.1% | -4 to +4 |
| 70 to 79 | 48,834 | 48,746 | -88 (-0.2%) | 99.1% | -3 to +2 |
| 80 and over | 21,941 | 21,879 | -62 (-0.3%) | 99.6% | -2 to +1 |
| 18 and over | 451,130 | 450,469 | -661 (-0.1%) | 71.5% | -30 to +20 |
| 21 and over | 427,808 | 426,462 | -1,346 (-0.3%) | 75.2% | -36 to +21 |
| 62 and over | 131,871 | 131,423 | -448 (-0.3%) | 95.6% | -7 to +3 |
| 67 and over | 92,379 | 92,289 | -90 (-0.1%) | 98.0% | -4 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 297,561 | 297,049 | -512 (-0.2%) | 82.0% | -22 to +19 |
| Female | 284,836 | 284,865 | +29 (+0.0%) | 82.9% | -14 to +20 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 18,367 | 18,359 | -8 (-0.0%) | 99.6% | -1 to +2 |
| Hispanic, Black | 234 | 159 | -75 (-32.1%) | 99.3% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 2,006 | 1,485 | -521 (-26.0%) | 98.5% | +0 to +0 |
| Hispanic, Asian | 211 | 129 | -82 (-38.9%) | 99.3% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 143 | 31 | -112 (-78.3%) | 99.3% | +0 to +0 |
| Hispanic, Other race | 16,344 | 16,106 | -238 (-1.5%) | 96.9% | -1 to +2 |
| Hispanic, Two or more races | 24,742 | 24,373 | -369 (-1.5%) | 97.6% | -1 to +2 |
| Not Hispanic, White | 473,791 | 476,271 | +2,480 (+0.5%) | 71.7% | -13 to +41 |
| Not Hispanic, Black | 4,895 | 4,674 | -221 (-4.5%) | 98.5% | +0 to +0 |
| Not Hispanic, American Indian and Alaska Native | 9,221 | 8,783 | -438 (-4.8%) | 98.2% | +0 to +0 |
| Not Hispanic, Asian | 4,565 | 4,236 | -329 (-7.2%) | 98.2% | -1 to +1 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 328 | 231 | -97 (-29.6%) | 99.3% | +0 to +0 |
| Not Hispanic, Other race | 4,266 | 3,880 | -386 (-9.0%) | 99.1% | +0 to +0 |
| Not Hispanic, Two or more races | 23,284 | 23,197 | -87 (-0.4%) | 98.5% | -2 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 286,028 | 285,731 | -297 (-0.1%) | 93.4% | -8 to +6 |
| Workers 16 to 64 | 265,992 | 265,741 | -251 (-0.1%) | 93.4% | -8 to +7 |
| Workers 65 and over | 20,036 | 19,990 | -46 (-0.2%) | 99.8% | -1 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 241,602 | 241,881 | +279 (+0.1%) | 82.9% | -11 to +24 |
| Public transit | 2,707 | 2,424 | -283 (-10.5%) | 97.8% | -1 to +1 |
| Bicycle | 2,016 | 1,809 | -207 (-10.3%) | 98.2% | -1 to +0 |
| Walked | 10,337 | 10,008 | -329 (-3.2%) | 96.5% | -3 to +1 |
| Worked from home | 26,834 | 26,516 | -318 (-1.2%) | 96.1% | -5 to +4 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 513,363 | 515,083 | +1,720 (+0.3%) | 61.4% | -27 to +46 |
| Spanish | 26,551 | 24,762 | -1,789 (-6.7%) | 92.3% | -16 to +3 |
| French, Haitian, Cajun | 1,000 | 906 | -94 (-9.4%) | 99.1% | +0 to +0 |
| West Germanic | 2,100 | 1,735 | -365 (-17.4%) | 98.5% | -2 to +0 |
| Korean | 298 | 162 | -136 (-45.6%) | 98.9% | +0 to +0 |
| Chinese | 692 | 637 | -55 (-7.9%) | 99.6% | +0 to +0 |
| Tagalog | 845 | 613 | -232 (-27.5%) | 98.5% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 252,346 | 251,417 | -929 (-0.4%) | 78.3% | -31 to +19 |
| Widowed | 26,894 | 26,736 | -158 (-0.6%) | 95.2% | -6 to +3 |
| Divorced or separated | 62,362 | 62,045 | -317 (-0.5%) | 89.3% | -14 to +9 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 207,342 | 207,104 | -238 (-0.1%) | 82.2% | -16 to +17 |
| Associate's degree | 46,402 | 46,146 | -256 (-0.6%) | 93.9% | -6 to +6 |
| Bachelor's degree | 76,056 | 75,308 | -748 (-1.0%) | 89.0% | -19 to +9 |
| Graduate or professional degree | 40,036 | 39,433 | -603 (-1.5%) | 94.3% | -9 to +5 |
| Doctorate | 5,757 | 5,474 | -283 (-4.9%) | 97.1% | -4 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 8,763 | 8,459 | -304 (-3.5%) | 97.6% | -4 to +2 |
| College undergraduate | 28,408 | 27,886 | -522 (-1.8%) | 92.3% | -16 to +5 |
| Graduate or professional school | 6,958 | 6,349 | -609 (-8.8%) | 96.3% | -5 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
