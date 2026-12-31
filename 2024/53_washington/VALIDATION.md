<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Washington: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_53_washington.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 5,293 | 5,293 |
| Households | 3,064,820 | 3,064,819 |
| Population | 7,816,116 | 7,795,008 |

56 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Adams County | 6,662 | 20,551 | [53001_adams.md](53001_adams.md) |
| Asotin County | 9,700 | 22,452 | [53003_asotin.md](53003_asotin.md) |
| Benton County | 80,438 | 211,288 | [53005_benton.md](53005_benton.md) |
| Chelan County | 33,247 | 80,088 | [53007_chelan.md](53007_chelan.md) |
| Clallam County | 36,531 | 77,632 | [53009_clallam.md](53009_clallam.md) |
| Clark County | 199,994 | 515,758 | [53011_clark.md](53011_clark.md) |
| Columbia County | 1,926 | 4,022 | [53013_columbia.md](53013_columbia.md) |
| Cowlitz County | 45,074 | 112,227 | [53015_cowlitz.md](53015_cowlitz.md) |
| Douglas County | 16,751 | 44,402 | [53017_douglas.md](53017_douglas.md) |
| Ferry County | 3,310 | 7,256 | [53019_ferry.md](53019_ferry.md) |
| Franklin County | 32,912 | 97,886 | [53021_franklin.md](53021_franklin.md) |
| Garfield County | 1,064 | 2,365 | [53023_garfield.md](53023_garfield.md) |
| Grant County | 38,584 | 101,565 | [53025_grant.md](53025_grant.md) |
| Grays Harbor County | 33,420 | 76,096 | [53027_grays_harbor.md](53027_grays_harbor.md) |
| Island County | 38,245 | 86,597 | [53029_island.md](53029_island.md) |
| Jefferson County | 16,979 | 33,643 | [53031_jefferson.md](53031_jefferson.md) |
| King County | 981,980 | 2,279,751 | [53033_king.md](53033_king.md) |
| Kitsap County | 115,780 | 277,443 | [53035_kitsap.md](53035_kitsap.md) |
| Kittitas County | 21,588 | 47,453 | [53037_kittitas.md](53037_kittitas.md) |
| Klickitat County | 10,390 | 23,424 | [53039_klickitat.md](53039_klickitat.md) |
| Lewis County | 33,734 | 84,953 | [53041_lewis.md](53041_lewis.md) |
| Lincoln County | 4,927 | 11,495 | [53043_lincoln.md](53043_lincoln.md) |
| Mason County | 27,689 | 67,304 | [53045_mason.md](53045_mason.md) |
| Okanogan County | 20,301 | 43,518 | [53047_okanogan.md](53047_okanogan.md) |
| Pacific County | 11,234 | 23,995 | [53049_pacific.md](53049_pacific.md) |
| Pend Oreille County | 6,067 | 14,177 | [53051_pend_oreille.md](53051_pend_oreille.md) |
| Pierce County | 373,037 | 928,604 | [53053_pierce.md](53053_pierce.md) |
| San Juan County | 9,197 | 18,561 | [53055_san_juan.md](53055_san_juan.md) |
| Skagit County | 54,152 | 131,235 | [53057_skagit.md](53057_skagit.md) |
| Skamania County | 5,131 | 12,400 | [53059_skamania.md](53059_skamania.md) |
| Snohomish County | 326,365 | 842,649 | [53061_snohomish.md](53061_snohomish.md) |
| Spokane County | 233,648 | 548,154 | [53063_spokane.md](53063_spokane.md) |
| Stevens County | 19,623 | 47,966 | [53065_stevens.md](53065_stevens.md) |
| Thurston County | 123,201 | 298,578 | [53067_thurston.md](53067_thurston.md) |
| Wahkiakum County | 2,129 | 4,671 | [53069_wahkiakum.md](53069_wahkiakum.md) |
| Walla Walla County | 28,495 | 61,649 | [53071_walla_walla.md](53071_walla_walla.md) |
| Whatcom County | 98,957 | 230,169 | [53073_whatcom.md](53073_whatcom.md) |
| Whitman County | 24,845 | 46,922 | [53075_whitman.md](53075_whitman.md) |
| Yakima County | 91,706 | 256,109 | [53077_yakima.md](53077_yakima.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 3,064,820 | 3,064,819 | -1 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 3,219,013 | 3,219,013 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 54,494 | 54,494 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 62,909 | 62,910 | +1 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 36,790 | 36,790 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 198,482 | 197,993 | -489 (-0.2%) | 98.0% | -1 to +0 |
| $15,000 to $29,999 | 216,108 | 215,728 | -380 (-0.2%) | 98.1% | -1 to +0 |
| $30,000 to $44,999 | 244,413 | 243,600 | -813 (-0.3%) | 97.8% | -1 to +1 |
| $45,000 to $59,999 | 258,125 | 257,546 | -579 (-0.2%) | 97.9% | -1 to +1 |
| $60,000 to $74,999 | 260,415 | 260,158 | -257 (-0.1%) | 98.0% | -1 to +1 |
| $75,000 to $99,999 | 381,370 | 381,938 | +568 (+0.1%) | 97.7% | +0 to +1 |
| $100,000 to $124,999 | 333,859 | 334,463 | +604 (+0.2%) | 97.7% | -1 to +1 |
| $125,000 to $149,999 | 255,808 | 256,060 | +252 (+0.1%) | 98.5% | +0 to +1 |
| $150,000 to $199,999 | 348,680 | 348,877 | +197 (+0.1%) | 98.0% | +0 to +1 |
| $200,000 or more | 567,560 | 568,456 | +896 (+0.2%) | 97.4% | +0 to +2 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 848,664 | 844,352 | -4,312 (-0.5%) | 81.1% | -13 to +8 |
| 2 people | 1,080,498 | 1,080,621 | +123 (+0.0%) | 90.4% | -5 to +5 |
| 3 people | 461,631 | 461,645 | +14 (+0.0%) | 93.9% | -3 to +4 |
| 4 or more people | 674,027 | 678,201 | +4,174 (+0.6%) | 82.2% | -8 to +13 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 897,881 | 897,362 | -519 (-0.1%) | 97.6% | -1 to +1 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 216,116 | 214,026 | -2,090 (-1.0%) | 93.9% | -4 to +2 |
| 1 vehicle | 933,857 | 932,241 | -1,616 (-0.2%) | 86.9% | -9 to +7 |
| 2 vehicles | 1,113,785 | 1,116,443 | +2,658 (+0.2%) | 87.0% | -5 to +11 |
| 3 vehicles | 508,174 | 508,351 | +177 (+0.0%) | 89.2% | -5 to +7 |
| 4 or more vehicles | 292,888 | 293,758 | +870 (+0.3%) | 90.2% | -3 to +7 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 1,954,777 | 1,949,957 | -4,820 (-0.2%) | 89.9% | -9 to +3 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 7,816,116 | 7,795,008 | -21,108 (-0.3%) | 81.4% | -32 to +12 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 901,151 | 897,576 | -3,575 (-0.4%) | 94.1% | -7 to +5 |
| 10 to 19 | 948,538 | 947,418 | -1,120 (-0.1%) | 94.0% | -5 to +5 |
| 20 to 24 | 482,036 | 479,139 | -2,897 (-0.6%) | 97.1% | -3 to +2 |
| 25 to 29 | 567,313 | 564,854 | -2,459 (-0.4%) | 97.2% | -3 to +2 |
| 30 to 39 | 1,202,449 | 1,198,924 | -3,525 (-0.3%) | 95.4% | -6 to +3 |
| 40 to 49 | 1,004,961 | 1,002,945 | -2,016 (-0.2%) | 96.3% | -4 to +3 |
| 50 to 59 | 923,470 | 921,249 | -2,221 (-0.2%) | 97.0% | -5 to +2 |
| 60 to 69 | 917,987 | 916,415 | -1,572 (-0.2%) | 97.5% | -3 to +2 |
| 70 to 79 | 590,079 | 589,214 | -865 (-0.1%) | 98.7% | -3 to +2 |
| 80 and over | 278,132 | 277,274 | -858 (-0.3%) | 98.9% | -1 to +1 |
| 18 and over | 6,144,889 | 6,128,512 | -16,377 (-0.3%) | 80.4% | -31 to +12 |
| 21 and over | 5,876,809 | 5,859,646 | -17,163 (-0.3%) | 81.3% | -26 to +12 |
| 62 and over | 1,590,758 | 1,587,067 | -3,691 (-0.2%) | 96.8% | -6 to +2 |
| 67 and over | 1,120,384 | 1,118,321 | -2,063 (-0.2%) | 98.2% | -3 to +2 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 3,935,474 | 3,923,996 | -11,478 (-0.3%) | 88.7% | -16 to +7 |
| Female | 3,880,642 | 3,871,012 | -9,630 (-0.2%) | 88.9% | -17 to +7 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 205,746 | 202,866 | -2,880 (-1.4%) | 97.7% | -1 to +1 |
| Hispanic, Black | 10,789 | 8,032 | -2,757 (-25.6%) | 98.9% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 30,940 | 27,067 | -3,873 (-12.5%) | 98.4% | +0 to +0 |
| Hispanic, Asian | 7,386 | 5,781 | -1,605 (-21.7%) | 99.3% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 2,039 | 1,068 | -971 (-47.6%) | 99.6% | +0 to +0 |
| Hispanic, Other race | 403,001 | 399,624 | -3,377 (-0.8%) | 96.6% | -2 to +2 |
| Hispanic, Two or more races | 463,713 | 460,747 | -2,966 (-0.6%) | 96.8% | -2 to +2 |
| Not Hispanic, White | 4,935,558 | 4,942,340 | +6,782 (+0.1%) | 85.8% | -10 to +21 |
| Not Hispanic, Black | 300,646 | 297,769 | -2,877 (-1.0%) | 97.8% | -1 to +1 |
| Not Hispanic, American Indian and Alaska Native | 60,588 | 58,709 | -1,879 (-3.1%) | 98.9% | +0 to +0 |
| Not Hispanic, Asian | 759,625 | 760,047 | +422 (+0.1%) | 97.4% | -2 to +3 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 54,679 | 51,227 | -3,452 (-6.3%) | 98.7% | +0 to +0 |
| Not Hispanic, Other race | 48,379 | 46,472 | -1,907 (-3.9%) | 98.7% | +0 to +0 |
| Not Hispanic, Two or more races | 533,027 | 533,259 | +232 (+0.0%) | 97.6% | -1 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 3,787,614 | 3,781,330 | -6,284 (-0.2%) | 93.1% | -11 to +3 |
| Workers 16 to 64 | 3,576,904 | 3,570,878 | -6,026 (-0.2%) | 93.1% | -10 to +3 |
| Workers 65 and over | 210,710 | 210,452 | -258 (-0.1%) | 99.5% | -1 to +0 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 2,728,027 | 2,727,964 | -63 (-0.0%) | 87.1% | -11 to +18 |
| Public transit | 130,508 | 126,742 | -3,766 (-2.9%) | 97.0% | -3 to +1 |
| Bicycle | 23,969 | 22,323 | -1,646 (-6.9%) | 99.0% | +0 to +0 |
| Walked | 115,120 | 111,698 | -3,422 (-3.0%) | 97.7% | -2 to +1 |
| Worked from home | 749,107 | 745,200 | -3,907 (-0.5%) | 94.4% | -6 to +5 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 5,800,400 | 5,794,864 | -5,536 (-0.1%) | 73.4% | -40 to +32 |
| Spanish | 665,921 | 655,859 | -10,062 (-1.5%) | 88.8% | -18 to +9 |
| French, Haitian, Cajun | 27,904 | 25,083 | -2,821 (-10.1%) | 98.7% | -1 to +0 |
| West Germanic | 29,626 | 28,742 | -884 (-3.0%) | 99.5% | +0 to +0 |
| Korean | 53,977 | 52,013 | -1,964 (-3.6%) | 98.9% | -1 to +0 |
| Chinese | 141,856 | 140,002 | -1,854 (-1.3%) | 98.4% | -2 to +1 |
| Tagalog | 64,246 | 62,020 | -2,226 (-3.5%) | 98.1% | -2 to +1 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 3,237,617 | 3,234,411 | -3,206 (-0.1%) | 82.8% | -24 to +21 |
| Widowed | 295,231 | 291,437 | -3,794 (-1.3%) | 95.7% | -6 to +3 |
| Divorced or separated | 802,787 | 797,955 | -4,832 (-0.6%) | 91.3% | -11 to +7 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 2,337,464 | 2,330,733 | -6,731 (-0.3%) | 83.8% | -22 to +18 |
| Associate's degree | 550,127 | 547,280 | -2,847 (-0.5%) | 93.1% | -7 to +6 |
| Bachelor's degree | 1,317,205 | 1,313,841 | -3,364 (-0.3%) | 89.8% | -11 to +10 |
| Graduate or professional degree | 754,677 | 750,889 | -3,788 (-0.5%) | 93.6% | -8 to +5 |
| Doctorate | 100,654 | 99,118 | -1,536 (-1.5%) | 98.9% | -2 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 103,551 | 99,212 | -4,339 (-4.2%) | 96.3% | -5 to +1 |
| College undergraduate | 345,365 | 338,894 | -6,471 (-1.9%) | 92.8% | -10 to +4 |
| Graduate or professional school | 96,682 | 93,386 | -3,296 (-3.4%) | 97.5% | -3 to +1 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
