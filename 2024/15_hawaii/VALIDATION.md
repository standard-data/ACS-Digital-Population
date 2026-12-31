<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Hawaii: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_15_hawaii.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 1,039 | 1,039 |
| Households | 492,453 | 492,452 |
| Population | 1,445,235 | 1,432,038 |

9 block group(s) were synthesized with a reduced set of controlled variables, because the full set could not be matched at the same time.

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Hawaii County | 76,642 | 203,836 | [15001_hawaii.md](15001_hawaii.md) |
| Honolulu County | 373,099 | 992,122 | [15003_honolulu.md](15003_honolulu.md) |
| Kalawao County | 61 | 68 | [15005_kalawao.md](15005_kalawao.md) |
| Kauai County | 24,381 | 72,480 | [15007_kauai.md](15007_kauai.md) |
| Maui County | 58,423 | 163,532 | [15009_maui.md](15009_maui.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 492,453 | 492,452 | -1 (-0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 532,606 | 532,606 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 9,765 | 9,765 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 24,977 | 24,978 | +1 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 5,411 | 5,411 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 34,424 | 33,863 | -561 (-1.6%) | 97.2% | -3 to +1 |
| $15,000 to $29,999 | 32,840 | 32,514 | -326 (-1.0%) | 97.9% | -2 to +0 |
| $30,000 to $44,999 | 35,595 | 35,407 | -188 (-0.5%) | 98.5% | -2 to +1 |
| $45,000 to $59,999 | 40,709 | 40,505 | -204 (-0.5%) | 97.7% | -2 to +1 |
| $60,000 to $74,999 | 40,383 | 40,296 | -87 (-0.2%) | 98.5% | -1 to +1 |
| $75,000 to $99,999 | 61,288 | 61,412 | +124 (+0.2%) | 97.9% | -1 to +2 |
| $100,000 to $124,999 | 53,793 | 53,755 | -38 (-0.1%) | 97.3% | -1 to +2 |
| $125,000 to $149,999 | 43,002 | 43,071 | +69 (+0.2%) | 98.1% | -1 to +2 |
| $150,000 to $199,999 | 59,505 | 59,925 | +420 (+0.7%) | 96.7% | -1 to +3 |
| $200,000 or more | 90,914 | 91,704 | +790 (+0.9%) | 94.9% | -1 to +5 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 123,187 | 120,345 | -2,842 (-2.3%) | 74.7% | -20 to +6 |
| 2 people | 157,949 | 155,799 | -2,150 (-1.4%) | 80.8% | -14 to +4 |
| 3 people | 78,570 | 78,087 | -483 (-0.6%) | 90.7% | -7 to +3 |
| 4 or more people | 132,747 | 138,221 | +5,474 (+4.1%) | 70.5% | -4 to +30 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 149,803 | 149,739 | -64 (-0.0%) | 96.0% | -2 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 40,330 | 38,956 | -1,374 (-3.4%) | 90.1% | -10 to +2 |
| 1 vehicle | 163,870 | 162,885 | -985 (-0.6%) | 76.7% | -16 to +10 |
| 2 vehicles | 169,708 | 169,820 | +112 (+0.1%) | 77.7% | -13 to +14 |
| 3 vehicles | 69,814 | 70,240 | +426 (+0.6%) | 82.2% | -9 to +11 |
| 4 or more vehicles | 48,731 | 50,551 | +1,820 (+3.7%) | 81.5% | -5 to +16 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 310,247 | 309,192 | -1,055 (-0.3%) | 83.3% | -13 to +7 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 1,445,235 | 1,432,038 | -13,197 (-0.9%) | 69.6% | -72 to +8 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 162,879 | 159,824 | -3,055 (-1.9%) | 90.0% | -18 to +4 |
| 10 to 19 | 165,082 | 163,282 | -1,800 (-1.1%) | 90.9% | -15 to +5 |
| 20 to 24 | 87,077 | 86,575 | -502 (-0.6%) | 95.3% | -7 to +3 |
| 25 to 29 | 92,640 | 90,968 | -1,672 (-1.8%) | 95.3% | -8 to +2 |
| 30 to 39 | 197,427 | 195,691 | -1,736 (-0.9%) | 91.7% | -15 to +4 |
| 40 to 49 | 178,321 | 176,932 | -1,389 (-0.8%) | 93.4% | -12 to +4 |
| 50 to 59 | 173,897 | 172,664 | -1,233 (-0.7%) | 94.4% | -9 to +3 |
| 60 to 69 | 181,175 | 180,512 | -663 (-0.4%) | 96.1% | -7 to +3 |
| 70 to 79 | 132,995 | 132,336 | -659 (-0.5%) | 97.9% | -5 to +2 |
| 80 and over | 73,742 | 73,254 | -488 (-0.7%) | 98.3% | -3 to +1 |
| 18 and over | 1,146,626 | 1,139,248 | -7,378 (-0.6%) | 70.7% | -45 to +15 |
| 21 and over | 1,101,921 | 1,094,154 | -7,767 (-0.7%) | 72.8% | -49 to +11 |
| 62 and over | 350,542 | 348,521 | -2,021 (-0.6%) | 91.0% | -15 to +4 |
| 67 and over | 258,813 | 257,775 | -1,038 (-0.4%) | 95.3% | -8 to +5 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 725,999 | 718,325 | -7,674 (-1.1%) | 78.6% | -43 to +6 |
| Female | 719,236 | 713,713 | -5,523 (-0.8%) | 80.1% | -37 to +7 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 17,011 | 16,337 | -674 (-4.0%) | 98.5% | -1 to +1 |
| Hispanic, Black | 1,813 | 1,415 | -398 (-22.0%) | 99.1% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 2,130 | 1,661 | -469 (-22.0%) | 99.0% | +0 to +0 |
| Hispanic, Asian | 7,849 | 7,464 | -385 (-4.9%) | 98.9% | -1 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 8,109 | 7,275 | -834 (-10.3%) | 98.7% | -1 to +0 |
| Hispanic, Other race | 19,275 | 18,858 | -417 (-2.2%) | 98.8% | -1 to +1 |
| Hispanic, Two or more races | 87,404 | 86,508 | -896 (-1.0%) | 97.4% | -5 to +2 |
| Not Hispanic, White | 302,359 | 301,461 | -898 (-0.3%) | 91.3% | -13 to +7 |
| Not Hispanic, Black | 25,507 | 24,804 | -703 (-2.8%) | 98.6% | -2 to +1 |
| Not Hispanic, American Indian and Alaska Native | 1,532 | 1,194 | -338 (-22.1%) | 99.3% | +0 to +0 |
| Not Hispanic, Asian | 525,952 | 522,205 | -3,747 (-0.7%) | 85.9% | -28 to +7 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 137,592 | 135,082 | -2,510 (-1.8%) | 94.6% | -10 to +2 |
| Not Hispanic, Other race | 5,454 | 4,793 | -661 (-12.1%) | 98.8% | +0 to +0 |
| Not Hispanic, Two or more races | 303,248 | 302,981 | -267 (-0.1%) | 91.7% | -10 to +8 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 696,107 | 693,021 | -3,086 (-0.4%) | 86.0% | -21 to +4 |
| Workers 16 to 64 | 635,337 | 632,353 | -2,984 (-0.5%) | 86.3% | -20 to +5 |
| Workers 65 and over | 60,770 | 60,668 | -102 (-0.2%) | 99.1% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 554,009 | 555,660 | +1,651 (+0.3%) | 76.5% | -22 to +35 |
| Public transit | 26,615 | 24,871 | -1,744 (-6.6%) | 93.3% | -11 to +4 |
| Bicycle | 6,074 | 5,388 | -686 (-11.3%) | 97.6% | -2 to +1 |
| Walked | 29,962 | 29,085 | -877 (-2.9%) | 96.1% | -6 to +3 |
| Worked from home | 66,904 | 65,962 | -942 (-1.4%) | 92.6% | -10 to +7 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 1,028,267 | 1,023,729 | -4,538 (-0.4%) | 64.0% | -76 to +56 |
| Spanish | 27,778 | 26,281 | -1,497 (-5.4%) | 93.9% | -10 to +3 |
| French, Haitian, Cajun | 3,851 | 3,380 | -471 (-12.2%) | 99.0% | -2 to +0 |
| West Germanic | 4,309 | 3,735 | -574 (-13.3%) | 98.6% | -2 to +0 |
| Korean | 14,632 | 14,441 | -191 (-1.3%) | 98.7% | -2 to +1 |
| Chinese | 34,754 | 34,304 | -450 (-1.3%) | 96.1% | -4 to +4 |
| Tagalog | 60,235 | 59,114 | -1,121 (-1.9%) | 90.6% | -13 to +7 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 586,698 | 586,041 | -657 (-0.1%) | 69.6% | -41 to +36 |
| Widowed | 71,703 | 70,172 | -1,531 (-2.1%) | 90.9% | -15 to +7 |
| Divorced or separated | 127,939 | 125,778 | -2,161 (-1.7%) | 85.5% | -27 to +9 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 475,206 | 471,421 | -3,785 (-0.8%) | 73.1% | -42 to +28 |
| Associate's degree | 112,217 | 111,202 | -1,015 (-0.9%) | 85.1% | -17 to +13 |
| Bachelor's degree | 235,100 | 233,445 | -1,655 (-0.7%) | 79.5% | -29 to +16 |
| Graduate or professional degree | 120,605 | 119,202 | -1,403 (-1.2%) | 87.9% | -14 to +10 |
| Doctorate | 16,594 | 15,758 | -836 (-5.0%) | 97.0% | -4 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 18,490 | 16,979 | -1,511 (-8.2%) | 93.2% | -12 to +2 |
| College undergraduate | 68,334 | 66,851 | -1,483 (-2.2%) | 88.4% | -15 to +9 |
| Graduate or professional school | 19,808 | 18,759 | -1,049 (-5.3%) | 96.1% | -8 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
