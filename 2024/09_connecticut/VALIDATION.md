<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Connecticut: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_09_connecticut.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 2,703 | 2,703 |
| Households | 1,434,007 | 1,434,006 |
| Population | 3,624,508 | 3,607,828 |

14 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Fairfield County | 376,838 | 961,486 | [09001_fairfield.md](09001_fairfield.md) |
| Hartford County | 386,388 | 896,692 | [09003_hartford.md](09003_hartford.md) |
| Litchfield County | 80,561 | 186,042 | [09005_litchfield.md](09005_litchfield.md) |
| Middlesex County | 76,772 | 165,753 | [09007_middlesex.md](09007_middlesex.md) |
| New Haven County | 374,836 | 863,148 | [09009_new_haven.md](09009_new_haven.md) |
| New London County | 120,767 | 267,869 | [09011_new_london.md](09011_new_london.md) |
| Tolland County | 69,130 | 149,977 | [09013_tolland.md](09013_tolland.md) |
| Windham County | 51,264 | 116,861 | [09015_windham.md](09015_windham.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 1,434,007 | 1,434,006 | -1 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 1,536,556 | 1,536,556 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 34,484 | 34,486 | +2 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 16,979 | 16,979 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 51,086 | 51,085 | -1 (-0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 108,691 | 107,712 | -979 (-0.9%) | 96.1% | -2 to +1 |
| $15,000 to $29,999 | 114,391 | 114,568 | +177 (+0.2%) | 96.9% | -1 to +2 |
| $30,000 to $44,999 | 119,406 | 118,951 | -455 (-0.4%) | 97.2% | -2 to +1 |
| $45,000 to $59,999 | 116,689 | 116,352 | -337 (-0.3%) | 96.3% | -1 to +1 |
| $60,000 to $74,999 | 112,817 | 112,731 | -86 (-0.1%) | 97.3% | -1 to +2 |
| $75,000 to $99,999 | 171,125 | 171,183 | +58 (+0.0%) | 96.0% | -1 to +3 |
| $100,000 to $124,999 | 141,458 | 141,657 | +199 (+0.1%) | 97.0% | -1 to +2 |
| $125,000 to $149,999 | 112,229 | 112,320 | +91 (+0.1%) | 97.6% | -1 to +2 |
| $150,000 to $199,999 | 162,575 | 162,809 | +234 (+0.1%) | 97.0% | -1 to +2 |
| $200,000 or more | 274,626 | 275,723 | +1,097 (+0.4%) | 96.6% | -1 to +3 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 416,723 | 415,799 | -924 (-0.2%) | 74.7% | -15 to +14 |
| 2 people | 478,246 | 478,614 | +368 (+0.1%) | 85.9% | -8 to +7 |
| 3 people | 234,856 | 234,171 | -685 (-0.3%) | 90.1% | -6 to +5 |
| 4 or more people | 304,182 | 305,422 | +1,240 (+0.4%) | 75.9% | -13 to +15 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 410,171 | 409,306 | -865 (-0.2%) | 95.5% | -3 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 125,948 | 122,838 | -3,110 (-2.5%) | 88.2% | -10 to +5 |
| 1 vehicle | 478,558 | 479,308 | +750 (+0.2%) | 78.8% | -13 to +17 |
| 2 vehicles | 533,264 | 536,525 | +3,261 (+0.6%) | 78.6% | -11 to +20 |
| 3 vehicles | 204,661 | 204,641 | -20 (-0.0%) | 84.0% | -8 to +10 |
| 4 or more vehicles | 91,576 | 90,694 | -882 (-1.0%) | 89.5% | -6 to +6 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 952,989 | 950,876 | -2,113 (-0.2%) | 83.4% | -15 to +8 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 3,624,508 | 3,607,828 | -16,680 (-0.5%) | 74.2% | -47 to +16 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 376,855 | 374,015 | -2,840 (-0.8%) | 90.8% | -11 to +8 |
| 10 to 19 | 454,682 | 453,755 | -927 (-0.2%) | 91.2% | -9 to +8 |
| 20 to 24 | 238,387 | 235,601 | -2,786 (-1.2%) | 96.3% | -6 to +3 |
| 25 to 29 | 224,297 | 221,162 | -3,135 (-1.4%) | 95.6% | -6 to +2 |
| 30 to 39 | 464,465 | 462,840 | -1,625 (-0.3%) | 93.1% | -9 to +5 |
| 40 to 49 | 441,000 | 439,408 | -1,592 (-0.4%) | 94.0% | -8 to +5 |
| 50 to 59 | 496,031 | 494,779 | -1,252 (-0.3%) | 94.9% | -7 to +5 |
| 60 to 69 | 472,483 | 471,435 | -1,048 (-0.2%) | 95.9% | -6 to +4 |
| 70 to 79 | 290,836 | 290,032 | -804 (-0.3%) | 98.4% | -4 to +2 |
| 80 and over | 165,472 | 164,801 | -671 (-0.4%) | 98.7% | -2 to +1 |
| 18 and over | 2,892,922 | 2,879,786 | -13,136 (-0.5%) | 72.8% | -43 to +17 |
| 21 and over | 2,744,051 | 2,730,691 | -13,360 (-0.5%) | 75.7% | -36 to +15 |
| 62 and over | 822,159 | 819,548 | -2,611 (-0.3%) | 93.7% | -10 to +4 |
| 67 and over | 578,966 | 576,973 | -1,993 (-0.3%) | 96.2% | -7 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 1,778,269 | 1,770,007 | -8,262 (-0.5%) | 84.1% | -23 to +11 |
| Female | 1,846,239 | 1,837,821 | -8,418 (-0.5%) | 82.9% | -29 to +12 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 118,579 | 116,509 | -2,070 (-1.7%) | 96.9% | -2 to +1 |
| Hispanic, Black | 28,016 | 24,956 | -3,060 (-10.9%) | 98.0% | -1 to +0 |
| Hispanic, American Indian and Alaska Native | 8,420 | 6,596 | -1,824 (-21.7%) | 98.4% | +0 to +0 |
| Hispanic, Asian | 2,466 | 1,257 | -1,209 (-49.0%) | 98.8% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 874 | 369 | -505 (-57.8%) | 99.7% | +0 to +0 |
| Hispanic, Other race | 248,171 | 243,828 | -4,343 (-1.8%) | 94.5% | -5 to +4 |
| Hispanic, Two or more races | 255,985 | 253,271 | -2,714 (-1.1%) | 95.1% | -6 to +3 |
| Not Hispanic, White | 2,242,719 | 2,252,946 | +10,227 (+0.5%) | 81.7% | -10 to +28 |
| Not Hispanic, Black | 356,149 | 352,182 | -3,967 (-1.1%) | 93.3% | -8 to +5 |
| Not Hispanic, American Indian and Alaska Native | 3,158 | 2,700 | -458 (-14.5%) | 99.6% | +0 to +0 |
| Not Hispanic, Asian | 172,094 | 170,939 | -1,155 (-0.7%) | 97.7% | -2 to +2 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 932 | 363 | -569 (-61.1%) | 99.5% | +0 to +0 |
| Not Hispanic, Other race | 31,193 | 28,306 | -2,887 (-9.3%) | 98.1% | -1 to +0 |
| Not Hispanic, Two or more races | 155,752 | 153,606 | -2,146 (-1.4%) | 97.5% | -3 to +2 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 1,814,693 | 1,809,046 | -5,647 (-0.3%) | 87.7% | -19 to +6 |
| Workers 16 to 64 | 1,673,374 | 1,667,989 | -5,385 (-0.3%) | 87.8% | -19 to +6 |
| Workers 65 and over | 141,319 | 141,057 | -262 (-0.2%) | 99.3% | -1 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 1,391,089 | 1,392,484 | +1,395 (+0.1%) | 78.1% | -21 to +32 |
| Public transit | 60,136 | 55,976 | -4,160 (-6.9%) | 94.5% | -9 to +3 |
| Bicycle | 3,536 | 2,649 | -887 (-25.1%) | 98.7% | +0 to +0 |
| Walked | 44,871 | 41,921 | -2,950 (-6.6%) | 95.4% | -6 to +2 |
| Worked from home | 291,021 | 288,310 | -2,711 (-0.9%) | 91.7% | -12 to +7 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 2,638,366 | 2,636,983 | -1,383 (-0.1%) | 66.2% | -56 to +52 |
| Spanish | 439,949 | 430,979 | -8,970 (-2.0%) | 81.5% | -35 to +18 |
| French, Haitian, Cajun | 41,014 | 38,882 | -2,132 (-5.2%) | 96.5% | -4 to +2 |
| West Germanic | 9,747 | 9,004 | -743 (-7.6%) | 99.1% | -1 to +0 |
| Korean | 6,711 | 5,668 | -1,043 (-15.5%) | 99.0% | +0 to +0 |
| Chinese | 31,982 | 30,324 | -1,658 (-5.2%) | 97.7% | -2 to +0 |
| Tagalog | 9,307 | 7,944 | -1,363 (-14.6%) | 98.2% | +0 to +0 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 1,432,915 | 1,434,609 | +1,694 (+0.1%) | 75.2% | -32 to +38 |
| Widowed | 163,792 | 160,792 | -3,000 (-1.8%) | 92.9% | -11 to +4 |
| Divorced or separated | 350,637 | 345,145 | -5,492 (-1.6%) | 86.2% | -24 to +11 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 1,058,095 | 1,052,971 | -5,124 (-0.5%) | 77.5% | -36 to +25 |
| Associate's degree | 195,081 | 192,746 | -2,335 (-1.2%) | 91.6% | -11 to +8 |
| Bachelor's degree | 595,631 | 594,638 | -993 (-0.2%) | 84.1% | -18 to +17 |
| Graduate or professional degree | 438,284 | 436,106 | -2,178 (-0.5%) | 87.6% | -16 to +12 |
| Doctorate | 51,148 | 49,681 | -1,467 (-2.9%) | 97.2% | -4 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 50,773 | 47,113 | -3,660 (-7.2%) | 94.3% | -9 to +3 |
| College undergraduate | 195,771 | 192,132 | -3,639 (-1.9%) | 88.6% | -17 to +9 |
| Graduate or professional school | 63,197 | 59,582 | -3,615 (-5.7%) | 95.7% | -7 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
