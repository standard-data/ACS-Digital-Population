<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# New Jersey: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_34_new_jersey.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 6,528 | 6,528 |
| Households | 3,507,701 | 3,507,699 |
| Population | 9,343,809 | 9,289,934 |

62 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Atlantic County | 115,632 | 274,744 | [34001_atlantic.md](34001_atlantic.md) |
| Bergen County | 365,923 | 957,235 | [34003_bergen.md](34003_bergen.md) |
| Burlington County | 187,755 | 466,113 | [34005_burlington.md](34005_burlington.md) |
| Camden County | 208,962 | 524,805 | [34007_camden.md](34007_camden.md) |
| Cape May County | 46,473 | 96,276 | [34009_cape_may.md](34009_cape_may.md) |
| Cumberland County | 62,861 | 151,768 | [34011_cumberland.md](34011_cumberland.md) |
| Essex County | 340,366 | 853,598 | [34013_essex.md](34013_essex.md) |
| Gloucester County | 119,252 | 306,166 | [34015_gloucester.md](34015_gloucester.md) |
| Hudson County | 307,289 | 715,975 | [34017_hudson.md](34017_hudson.md) |
| Hunterdon County | 53,503 | 130,220 | [34019_hunterdon.md](34019_hunterdon.md) |
| Mercer County | 161,505 | 381,003 | [34021_mercer.md](34021_mercer.md) |
| Middlesex County | 332,984 | 865,972 | [34023_middlesex.md](34023_middlesex.md) |
| Monmouth County | 258,435 | 642,885 | [34025_monmouth.md](34025_monmouth.md) |
| Morris County | 201,988 | 513,866 | [34027_morris.md](34027_morris.md) |
| Ocean County | 250,859 | 645,435 | [34029_ocean.md](34029_ocean.md) |
| Passaic County | 187,645 | 516,663 | [34031_passaic.md](34031_passaic.md) |
| Salem County | 26,229 | 64,785 | [34033_salem.md](34033_salem.md) |
| Somerset County | 134,770 | 348,929 | [34035_somerset.md](34035_somerset.md) |
| Sussex County | 59,351 | 146,045 | [34037_sussex.md](34037_sussex.md) |
| Union County | 209,021 | 576,615 | [34039_union.md](34039_union.md) |
| Warren County | 47,356 | 110,836 | [34041_warren.md](34041_warren.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 3,507,701 | 3,507,699 | -2 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 3,678,159 | 3,678,159 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 79,137 | 79,141 | +4 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 30,100 | 30,099 | -1 (-0.0%) | 100.0% | +0 to +0 |
| College housing | 61,221 | 61,220 | -1 (-0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 239,495 | 237,937 | -1,558 (-0.7%) | 96.3% | -2 to +1 |
| $15,000 to $29,999 | 254,562 | 253,300 | -1,262 (-0.5%) | 96.3% | -2 to +1 |
| $30,000 to $44,999 | 272,568 | 272,235 | -333 (-0.1%) | 96.2% | -2 to +2 |
| $45,000 to $59,999 | 265,570 | 265,271 | -299 (-0.1%) | 96.0% | -1 to +2 |
| $60,000 to $74,999 | 271,200 | 270,114 | -1,086 (-0.4%) | 96.9% | -1 to +2 |
| $75,000 to $99,999 | 396,821 | 398,030 | +1,209 (+0.3%) | 95.5% | -1 to +3 |
| $100,000 to $124,999 | 351,280 | 351,429 | +149 (+0.0%) | 96.3% | -1 to +2 |
| $125,000 to $149,999 | 282,986 | 282,923 | -63 (-0.0%) | 96.5% | -1 to +2 |
| $150,000 to $199,999 | 414,092 | 414,513 | +421 (+0.1%) | 95.6% | -1 to +3 |
| $200,000 or more | 759,127 | 761,947 | +2,820 (+0.4%) | 94.2% | -1 to +5 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 927,585 | 926,565 | -1,020 (-0.1%) | 76.8% | -13 to +12 |
| 2 people | 1,092,257 | 1,091,522 | -735 (-0.1%) | 86.0% | -8 to +7 |
| 3 people | 599,244 | 596,767 | -2,477 (-0.4%) | 90.0% | -7 to +5 |
| 4 or more people | 888,615 | 892,845 | +4,230 (+0.5%) | 76.2% | -12 to +16 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 1,093,692 | 1,092,687 | -1,005 (-0.1%) | 95.2% | -3 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 389,559 | 383,734 | -5,825 (-1.5%) | 85.7% | -12 to +7 |
| 1 vehicle | 1,230,134 | 1,236,068 | +5,934 (+0.5%) | 75.2% | -15 to +20 |
| 2 vehicles | 1,246,724 | 1,253,151 | +6,427 (+0.5%) | 75.8% | -14 to +20 |
| 3 vehicles | 437,700 | 434,935 | -2,765 (-0.6%) | 83.1% | -11 to +9 |
| 4 or more vehicles | 203,584 | 199,811 | -3,773 (-1.9%) | 88.9% | -7 to +5 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 2,239,128 | 2,229,859 | -9,269 (-0.4%) | 81.0% | -18 to +8 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 9,343,809 | 9,289,934 | -53,875 (-0.6%) | 74.5% | -56 to +14 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 1,080,057 | 1,065,575 | -14,482 (-1.3%) | 90.6% | -16 to +6 |
| 10 to 19 | 1,179,626 | 1,168,902 | -10,724 (-0.9%) | 90.4% | -13 to +8 |
| 20 to 24 | 560,924 | 555,534 | -5,390 (-1.0%) | 94.8% | -8 to +3 |
| 25 to 29 | 584,195 | 577,561 | -6,634 (-1.1%) | 95.2% | -7 to +3 |
| 30 to 39 | 1,253,220 | 1,248,800 | -4,420 (-0.4%) | 91.9% | -10 to +7 |
| 40 to 49 | 1,192,706 | 1,188,602 | -4,104 (-0.3%) | 92.5% | -9 to +6 |
| 50 to 59 | 1,265,373 | 1,263,483 | -1,890 (-0.1%) | 93.5% | -8 to +6 |
| 60 to 69 | 1,143,232 | 1,140,962 | -2,270 (-0.2%) | 94.8% | -7 to +5 |
| 70 to 79 | 703,766 | 701,674 | -2,092 (-0.3%) | 97.8% | -4 to +3 |
| 80 and over | 380,710 | 378,841 | -1,869 (-0.5%) | 98.8% | -3 to +1 |
| 18 and over | 7,306,164 | 7,279,532 | -26,632 (-0.4%) | 71.9% | -42 to +18 |
| 21 and over | 6,977,018 | 6,950,442 | -26,576 (-0.4%) | 73.9% | -35 to +17 |
| 62 and over | 1,970,852 | 1,964,971 | -5,881 (-0.3%) | 92.7% | -10 to +6 |
| 67 and over | 1,382,024 | 1,377,692 | -4,332 (-0.3%) | 94.9% | -8 to +4 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 4,598,393 | 4,567,913 | -30,480 (-0.7%) | 82.9% | -33 to +10 |
| Female | 4,745,416 | 4,722,021 | -23,395 (-0.5%) | 81.9% | -32 to +12 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 283,707 | 276,870 | -6,837 (-2.4%) | 97.2% | -2 to +1 |
| Hispanic, Black | 57,403 | 51,812 | -5,591 (-9.7%) | 98.0% | -1 to +0 |
| Hispanic, American Indian and Alaska Native | 46,166 | 37,977 | -8,189 (-17.7%) | 98.1% | +0 to +0 |
| Hispanic, Asian | 8,179 | 5,827 | -2,352 (-28.8%) | 99.0% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 726 | 339 | -387 (-53.3%) | 99.8% | +0 to +0 |
| Hispanic, Other race | 872,456 | 863,232 | -9,224 (-1.1%) | 93.4% | -7 to +4 |
| Hispanic, Two or more races | 830,323 | 821,592 | -8,731 (-1.1%) | 94.3% | -6 to +4 |
| Not Hispanic, White | 4,759,979 | 4,770,328 | +10,349 (+0.2%) | 85.2% | -10 to +22 |
| Not Hispanic, Black | 1,136,658 | 1,126,700 | -9,958 (-0.9%) | 91.9% | -11 to +5 |
| Not Hispanic, American Indian and Alaska Native | 6,569 | 4,945 | -1,624 (-24.7%) | 99.4% | +0 to +0 |
| Not Hispanic, Asian | 938,728 | 938,637 | -91 (-0.0%) | 96.0% | -3 to +3 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 1,939 | 938 | -1,001 (-51.6%) | 99.6% | +0 to +0 |
| Not Hispanic, Other race | 74,315 | 67,947 | -6,368 (-8.6%) | 98.3% | +0 to +0 |
| Not Hispanic, Two or more races | 326,661 | 322,790 | -3,871 (-1.2%) | 97.4% | -2 to +1 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 4,582,367 | 4,568,170 | -14,197 (-0.3%) | 87.3% | -22 to +8 |
| Workers 16 to 64 | 4,237,033 | 4,223,663 | -13,370 (-0.3%) | 87.1% | -21 to +8 |
| Workers 65 and over | 345,334 | 344,507 | -827 (-0.2%) | 99.0% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 3,204,476 | 3,210,065 | +5,589 (+0.2%) | 75.1% | -26 to +36 |
| Public transit | 372,235 | 364,680 | -7,555 (-2.0%) | 90.1% | -14 to +8 |
| Bicycle | 14,152 | 10,723 | -3,429 (-24.2%) | 98.3% | +0 to +0 |
| Walked | 118,406 | 109,416 | -8,990 (-7.6%) | 94.6% | -8 to +3 |
| Worked from home | 770,990 | 762,981 | -8,009 (-1.0%) | 89.0% | -15 to +10 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 5,894,484 | 5,884,506 | -9,978 (-0.2%) | 65.1% | -63 to +52 |
| Spanish | 1,514,828 | 1,485,386 | -29,442 (-1.9%) | 78.0% | -47 to +27 |
| French, Haitian, Cajun | 99,393 | 88,232 | -11,161 (-11.2%) | 95.1% | -6 to +1 |
| West Germanic | 31,882 | 28,255 | -3,627 (-11.4%) | 98.9% | -1 to +0 |
| Korean | 79,258 | 76,380 | -2,878 (-3.6%) | 98.1% | -1 to +0 |
| Chinese | 129,987 | 127,212 | -2,775 (-2.1%) | 97.7% | -2 to +1 |
| Tagalog | 79,726 | 75,008 | -4,718 (-5.9%) | 97.2% | -3 to +1 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 3,781,508 | 3,782,460 | +952 (+0.0%) | 71.6% | -41 to +42 |
| Widowed | 422,629 | 413,352 | -9,277 (-2.2%) | 91.5% | -13 to +6 |
| Divorced or separated | 791,170 | 780,748 | -10,422 (-1.3%) | 84.3% | -25 to +14 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 2,630,160 | 2,620,057 | -10,103 (-0.4%) | 74.7% | -37 to +31 |
| Associate's degree | 439,854 | 430,647 | -9,207 (-2.1%) | 90.1% | -14 to +8 |
| Bachelor's degree | 1,701,030 | 1,698,392 | -2,638 (-0.2%) | 80.3% | -24 to +24 |
| Graduate or professional degree | 1,026,614 | 1,021,927 | -4,687 (-0.5%) | 85.9% | -17 to +14 |
| Doctorate | 118,289 | 114,365 | -3,924 (-3.3%) | 97.4% | -4 to +2 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 160,362 | 149,279 | -11,083 (-6.9%) | 92.9% | -12 to +3 |
| College undergraduate | 453,627 | 438,898 | -14,729 (-3.2%) | 87.5% | -22 to +9 |
| Graduate or professional school | 144,861 | 137,014 | -7,847 (-5.4%) | 94.9% | -9 to +3 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
