<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Massachusetts: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_25_massachusetts.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 5,076 | 5,076 |
| Households | 2,785,042 | 2,785,026 |
| Population | 7,044,056 | 7,021,676 |

37 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Barnstable County | 108,736 | 230,858 | [25001_barnstable.md](25001_barnstable.md) |
| Berkshire County | 63,729 | 128,211 | [25003_berkshire.md](25003_berkshire.md) |
| Bristol County | 248,312 | 581,959 | [25005_bristol.md](25005_bristol.md) |
| Dukes County | 7,844 | 19,427 | [25007_dukes.md](25007_dukes.md) |
| Essex County | 330,435 | 809,695 | [25009_essex.md](25009_essex.md) |
| Franklin County | 33,184 | 71,019 | [25011_franklin.md](25011_franklin.md) |
| Hampden County | 197,839 | 459,322 | [25013_hampden.md](25013_hampden.md) |
| Hampshire County | 85,291 | 162,045 | [25015_hampshire.md](25015_hampshire.md) |
| Middlesex County | 693,631 | 1,636,647 | [25017_middlesex.md](25017_middlesex.md) |
| Nantucket County | 5,511 | 14,400 | [25019_nantucket.md](25019_nantucket.md) |
| Norfolk County | 301,666 | 729,708 | [25021_norfolk.md](25021_norfolk.md) |
| Plymouth County | 214,287 | 534,310 | [25023_plymouth.md](25023_plymouth.md) |
| Suffolk County | 375,615 | 778,555 | [25025_suffolk.md](25025_suffolk.md) |
| Worcester County | 364,038 | 865,520 | [25027_worcester.md](25027_worcester.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 2,785,042 | 2,785,026 | -16 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 3,030,118 | 3,030,118 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 59,239 | 59,250 | +11 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 35,508 | 35,514 | +6 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 150,329 | 150,328 | -1 (-0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 215,710 | 215,380 | -330 (-0.2%) | 97.1% | -1 to +1 |
| $15,000 to $29,999 | 221,967 | 221,469 | -498 (-0.2%) | 97.6% | -1 to +1 |
| $30,000 to $44,999 | 209,239 | 208,605 | -634 (-0.3%) | 97.6% | -1 to +1 |
| $45,000 to $59,999 | 197,895 | 197,858 | -37 (-0.0%) | 97.7% | -1 to +1 |
| $60,000 to $74,999 | 203,452 | 202,901 | -551 (-0.3%) | 97.5% | -1 to +1 |
| $75,000 to $99,999 | 298,075 | 298,432 | +357 (+0.1%) | 97.3% | -1 to +2 |
| $100,000 to $124,999 | 265,810 | 265,786 | -24 (-0.0%) | 97.8% | -1 to +1 |
| $125,000 to $149,999 | 222,092 | 222,014 | -78 (-0.0%) | 98.1% | -1 to +1 |
| $150,000 to $199,999 | 330,817 | 330,733 | -84 (-0.0%) | 97.2% | -1 to +2 |
| $200,000 or more | 619,985 | 621,848 | +1,863 (+0.3%) | 96.1% | -1 to +3 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 800,741 | 801,539 | +798 (+0.1%) | 77.3% | -12 to +12 |
| 2 people | 928,220 | 929,494 | +1,274 (+0.1%) | 88.7% | -5 to +7 |
| 3 people | 460,693 | 459,070 | -1,623 (-0.4%) | 90.5% | -6 to +5 |
| 4 or more people | 595,388 | 594,923 | -465 (-0.1%) | 80.4% | -11 to +11 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 776,530 | 774,858 | -1,672 (-0.2%) | 96.1% | -3 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 326,673 | 322,586 | -4,087 (-1.3%) | 88.2% | -10 to +5 |
| 1 vehicle | 1,004,422 | 1,008,997 | +4,575 (+0.5%) | 79.8% | -11 to +18 |
| 2 vehicles | 993,679 | 996,557 | +2,878 (+0.3%) | 81.1% | -11 to +15 |
| 3 vehicles | 315,737 | 314,891 | -846 (-0.3%) | 88.2% | -6 to +7 |
| 4 or more vehicles | 144,531 | 141,995 | -2,536 (-1.8%) | 92.0% | -5 to +4 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 1,741,158 | 1,736,666 | -4,492 (-0.3%) | 86.1% | -12 to +5 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 7,044,056 | 7,021,676 | -22,380 (-0.3%) | 78.1% | -39 to +14 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 715,221 | 710,822 | -4,399 (-0.6%) | 92.4% | -10 to +6 |
| 10 to 19 | 858,236 | 856,528 | -1,708 (-0.2%) | 92.3% | -8 to +8 |
| 20 to 24 | 483,297 | 483,111 | -186 (-0.0%) | 96.0% | -4 to +3 |
| 25 to 29 | 489,062 | 484,783 | -4,279 (-0.9%) | 96.3% | -5 to +2 |
| 30 to 39 | 977,872 | 975,045 | -2,827 (-0.3%) | 94.0% | -7 to +5 |
| 40 to 49 | 852,956 | 850,293 | -2,663 (-0.3%) | 95.2% | -6 to +4 |
| 50 to 59 | 932,823 | 930,305 | -2,518 (-0.3%) | 95.7% | -6 to +4 |
| 60 to 69 | 884,997 | 883,463 | -1,534 (-0.2%) | 97.1% | -4 to +3 |
| 70 to 79 | 553,828 | 552,722 | -1,106 (-0.2%) | 98.6% | -3 to +2 |
| 80 and over | 295,764 | 294,604 | -1,160 (-0.4%) | 99.1% | -2 to +1 |
| 18 and over | 5,679,875 | 5,664,030 | -15,845 (-0.3%) | 76.2% | -36 to +16 |
| 21 and over | 5,369,217 | 5,354,893 | -14,324 (-0.3%) | 79.3% | -30 to +15 |
| 62 and over | 1,543,826 | 1,539,662 | -4,164 (-0.3%) | 94.4% | -8 to +3 |
| 67 and over | 1,087,053 | 1,083,396 | -3,657 (-0.3%) | 96.6% | -6 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 3,442,331 | 3,429,680 | -12,651 (-0.4%) | 86.1% | -23 to +9 |
| Female | 3,601,725 | 3,591,996 | -9,729 (-0.3%) | 86.4% | -21 to +10 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 143,883 | 139,040 | -4,843 (-3.4%) | 97.2% | -2 to +1 |
| Hispanic, Black | 31,679 | 27,778 | -3,901 (-12.3%) | 98.2% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 11,622 | 8,473 | -3,149 (-27.1%) | 98.8% | +0 to +0 |
| Hispanic, Asian | 3,613 | 2,062 | -1,551 (-42.9%) | 99.3% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 623 | 254 | -369 (-59.2%) | 99.8% | +0 to +0 |
| Hispanic, Other race | 324,036 | 319,079 | -4,957 (-1.5%) | 95.9% | -3 to +2 |
| Hispanic, Two or more races | 421,397 | 415,952 | -5,445 (-1.3%) | 95.8% | -5 to +2 |
| Not Hispanic, White | 4,691,391 | 4,709,029 | +17,638 (+0.4%) | 83.2% | -9 to +25 |
| Not Hispanic, Black | 450,251 | 445,943 | -4,308 (-1.0%) | 95.3% | -4 to +3 |
| Not Hispanic, American Indian and Alaska Native | 5,405 | 3,942 | -1,463 (-27.1%) | 99.1% | +0 to +0 |
| Not Hispanic, Asian | 510,868 | 509,802 | -1,066 (-0.2%) | 97.2% | -1 to +3 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 1,666 | 770 | -896 (-53.8%) | 99.4% | +0 to +0 |
| Not Hispanic, Other race | 87,676 | 83,998 | -3,678 (-4.2%) | 98.5% | +0 to +1 |
| Not Hispanic, Two or more races | 359,946 | 355,554 | -4,392 (-1.2%) | 97.1% | -2 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 3,629,298 | 3,620,742 | -8,556 (-0.2%) | 90.0% | -17 to +5 |
| Workers 16 to 64 | 3,351,817 | 3,343,649 | -8,168 (-0.2%) | 90.1% | -16 to +5 |
| Workers 65 and over | 277,481 | 277,093 | -388 (-0.1%) | 99.6% | -1 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 2,475,424 | 2,475,118 | -306 (-0.0%) | 81.0% | -20 to +26 |
| Public transit | 236,091 | 232,075 | -4,016 (-1.7%) | 92.8% | -8 to +5 |
| Bicycle | 29,223 | 26,809 | -2,414 (-8.3%) | 98.3% | -1 to +0 |
| Walked | 149,600 | 144,645 | -4,955 (-3.3%) | 95.7% | -5 to +2 |
| Worked from home | 676,607 | 671,712 | -4,895 (-0.7%) | 91.0% | -11 to +8 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 5,015,860 | 5,014,489 | -1,371 (-0.0%) | 70.2% | -47 to +46 |
| Spanish | 646,141 | 630,546 | -15,595 (-2.4%) | 85.2% | -30 to +13 |
| French, Haitian, Cajun | 129,556 | 124,026 | -5,530 (-4.3%) | 94.8% | -6 to +3 |
| West Germanic | 20,051 | 18,862 | -1,189 (-5.9%) | 99.4% | -1 to +0 |
| Korean | 18,651 | 17,441 | -1,210 (-6.5%) | 99.0% | +0 to +0 |
| Chinese | 145,187 | 142,722 | -2,465 (-1.7%) | 97.0% | -2 to +1 |
| Tagalog | 7,961 | 6,710 | -1,251 (-15.7%) | 99.2% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 2,752,629 | 2,753,363 | +734 (+0.0%) | 77.7% | -30 to +34 |
| Widowed | 299,595 | 294,663 | -4,932 (-1.6%) | 94.2% | -9 to +4 |
| Divorced or separated | 642,807 | 635,461 | -7,346 (-1.1%) | 88.5% | -17 to +9 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 1,826,857 | 1,821,299 | -5,558 (-0.3%) | 79.9% | -29 to +25 |
| Associate's degree | 371,869 | 366,239 | -5,630 (-1.5%) | 92.9% | -10 to +6 |
| Bachelor's degree | 1,271,684 | 1,268,578 | -3,106 (-0.2%) | 85.0% | -17 to +16 |
| Graduate or professional degree | 918,481 | 916,147 | -2,334 (-0.3%) | 88.8% | -12 to +12 |
| Doctorate | 167,782 | 164,775 | -3,007 (-1.8%) | 97.3% | -4 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 100,541 | 94,570 | -5,971 (-5.9%) | 95.9% | -7 to +2 |
| College undergraduate | 406,964 | 400,501 | -6,463 (-1.6%) | 90.0% | -15 to +7 |
| Graduate or professional school | 149,197 | 144,172 | -5,025 (-3.4%) | 95.6% | -7 to +3 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
