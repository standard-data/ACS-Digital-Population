<!-- motionworks-logo -->
<a href="https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/motionworks-logo-white.png"><img src="../../assets/motionworks-logo.svg" alt="Motionworks" height="32" align="right"></picture></a>

# Alaska: validation

Release 2024 (ACS 5-Year 2020–2024). Data file: `2024_02_alaska.zip` on the [2024 release](https://github.com/standard-data/ACS-Digital-Population/releases/tag/2024). [All states](../VALIDATION.md).

Each controlled variable is compared with its control total, the ACS 5-year estimate, in every block group. The tables give the totals over the state, the share of block groups within ±5 households or ±10 people of the control total, and the 5th to 95th percentile range of the block group differences. The charts show the full spread: each box covers the middle half of the block groups, the line inside it is the median, and the whiskers reach the 5th and 95th percentiles.

## Summary

| Measure | Control total | Digital total |
| :--- | ---: | ---: |
| Block groups with residents | 503 | 503 |
| Households | 270,533 | 270,533 |
| Population | 735,706 | 728,853 |

## Counties

| County | Household records (incl. group quarters) | Persons | Validation |
| :--- | ---: | ---: | :--- |
| Aleutians East Borough | 2,139 | 3,507 | [02013_aleutians_east_borough.md](02013_aleutians_east_borough.md) |
| Aleutians West Census Area | 2,847 | 4,879 | [02016_aleutians_west_census_area.md](02016_aleutians_west_census_area.md) |
| Anchorage Municipality | 116,171 | 283,762 | [02020_anchorage_municipality.md](02020_anchorage_municipality.md) |
| Bethel Census Area | 5,675 | 18,362 | [02050_bethel_census_area.md](02050_bethel_census_area.md) |
| Bristol Bay Borough | 539 | 918 | [02060_bristol_bay_borough.md](02060_bristol_bay_borough.md) |
| Chugach Census Area | 3,292 | 6,898 | [02063_chugach_census_area.md](02063_chugach_census_area.md) |
| Copper River Census Area | 1,242 | 2,635 | [02066_copper_river_census_area.md](02066_copper_river_census_area.md) |
| Denali Borough | 1,340 | 1,967 | [02068_denali_borough.md](02068_denali_borough.md) |
| Dillingham Census Area | 1,765 | 4,724 | [02070_dillingham_census_area.md](02070_dillingham_census_area.md) |
| Fairbanks North Star Borough | 40,483 | 94,399 | [02090_fairbanks_north_star_borough.md](02090_fairbanks_north_star_borough.md) |
| Haines Borough | 974 | 2,055 | [02100_haines_borough.md](02100_haines_borough.md) |
| Hoonah-Angoon Census Area | 1,089 | 2,295 | [02105_hoonah_angoon_census_area.md](02105_hoonah_angoon_census_area.md) |
| Juneau City and Borough | 13,929 | 31,615 | [02110_juneau_city_and_borough.md](02110_juneau_city_and_borough.md) |
| Kenai Peninsula Borough | 26,320 | 60,371 | [02122_kenai_peninsula_borough.md](02122_kenai_peninsula_borough.md) |
| Ketchikan Gateway Borough | 6,065 | 13,762 | [02130_ketchikan_gateway_borough.md](02130_ketchikan_gateway_borough.md) |
| Kodiak Island Borough | 5,269 | 12,770 | [02150_kodiak_island_borough.md](02150_kodiak_island_borough.md) |
| Kusilvak Census Area | 2,113 | 8,165 | [02158_kusilvak_census_area.md](02158_kusilvak_census_area.md) |
| Lake and Peninsula Borough | 526 | 1,013 | [02164_lake_and_peninsula_borough.md](02164_lake_and_peninsula_borough.md) |
| Matanuska-Susitna Borough | 42,523 | 112,958 | [02170_matanuska_susitna_borough.md](02170_matanuska_susitna_borough.md) |
| Nome Census Area | 3,318 | 9,866 | [02180_nome_census_area.md](02180_nome_census_area.md) |
| North Slope Borough | 5,346 | 10,794 | [02185_north_slope_borough.md](02185_north_slope_borough.md) |
| Northwest Arctic Borough | 2,305 | 7,439 | [02188_northwest_arctic_borough.md](02188_northwest_arctic_borough.md) |
| Petersburg Borough | 1,651 | 3,469 | [02195_petersburg_borough.md](02195_petersburg_borough.md) |
| Prince of Wales-Hyder Census Area | 2,566 | 5,727 | [02198_prince_of_wales_hyder_census_area.md](02198_prince_of_wales_hyder_census_area.md) |
| Sitka City and Borough | 3,841 | 8,381 | [02220_sitka_city_and_borough.md](02220_sitka_city_and_borough.md) |
| Skagway Municipality | 707 | 1,244 | [02230_skagway_municipality.md](02230_skagway_municipality.md) |
| Southeast Fairbanks Census Area | 3,123 | 7,011 | [02240_southeast_fairbanks_census_area.md](02240_southeast_fairbanks_census_area.md) |
| Wrangell City and Borough | 1,032 | 2,078 | [02275_wrangell_city_and_borough.md](02275_wrangell_city_and_borough.md) |
| Yakutat City and Borough | 339 | 546 | [02282_yakutat_city_and_borough.md](02282_yakutat_city_and_borough.md) |
| Yukon-Koyukuk Census Area | 2,773 | 5,243 | [02290_yukon_koyukuk_census_area.md](02290_yukon_koyukuk_census_area.md) |

## Household controls

![Household controls by block group](households.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Households | 270,533 | 270,533 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Households plus group-quarters residents | 301,302 | 301,302 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Group-quarters residents**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Institutional | 7,330 | 7,330 | +0 (+0.0%) | 100.0% | +0 to +0 |
| Other non-institutional | 21,556 | 21,556 | +0 (+0.0%) | 100.0% | +0 to +0 |
| College housing | 1,883 | 1,883 | +0 (+0.0%) | 100.0% | +0 to +0 |

**Household income**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Under $15,000 | 15,824 | 15,619 | -205 (-1.3%) | 97.2% | -2 to +1 |
| $15,000 to $29,999 | 20,734 | 20,679 | -55 (-0.3%) | 96.2% | -2 to +2 |
| $30,000 to $44,999 | 22,606 | 22,510 | -96 (-0.4%) | 96.2% | -2 to +1 |
| $45,000 to $59,999 | 23,406 | 23,279 | -127 (-0.5%) | 96.6% | -2 to +1 |
| $60,000 to $74,999 | 25,209 | 25,070 | -139 (-0.6%) | 96.2% | -2 to +2 |
| $75,000 to $99,999 | 36,803 | 37,027 | +224 (+0.6%) | 94.0% | -1 to +5 |
| $100,000 to $124,999 | 30,730 | 30,775 | +45 (+0.1%) | 93.4% | -2 to +3 |
| $125,000 to $149,999 | 23,143 | 23,062 | -81 (-0.3%) | 97.4% | -2 to +2 |
| $150,000 to $199,999 | 32,455 | 32,524 | +69 (+0.2%) | 96.2% | -2 to +3 |
| $200,000 or more | 39,623 | 39,988 | +365 (+0.9%) | 94.8% | -1 to +5 |

**Household size**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 1 person | 76,856 | 75,693 | -1,163 (-1.5%) | 67.6% | -22 to +14 |
| 2 people | 91,710 | 91,709 | -1 (-0.0%) | 84.5% | -9 to +8 |
| 3 people | 38,819 | 39,066 | +247 (+0.6%) | 86.7% | -6 to +8 |
| 4 or more people | 63,148 | 64,065 | +917 (+1.5%) | 72.8% | -12 to +22 |

**Children**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| With children under 18 | 85,556 | 85,439 | -117 (-0.1%) | 94.8% | -3 to +2 |

**Vehicles available**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| No vehicle | 24,445 | 23,827 | -618 (-2.5%) | 87.3% | -10 to +5 |
| 1 vehicle | 84,535 | 84,258 | -277 (-0.3%) | 74.4% | -26 to +15 |
| 2 vehicles | 98,495 | 98,986 | +491 (+0.5%) | 73.6% | -13 to +20 |
| 3 vehicles | 41,512 | 41,678 | +166 (+0.4%) | 81.1% | -10 to +12 |
| 4 or more vehicles | 21,546 | 21,784 | +238 (+1.1%) | 86.9% | -5 to +8 |

**Tenure**

| Variable | Control total | Digital total | Difference | Block groups within ±5 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Owner occupied | 180,833 | 180,102 | -731 (-0.4%) | 78.5% | -20 to +13 |

## Person controls

![Person controls by block group](persons.png)

**Totals**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Population | 735,706 | 728,853 | -6,853 (-0.9%) | 67.4% | -67 to +16 |

**Age**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 0 to 9 | 96,955 | 95,915 | -1,040 (-1.1%) | 89.5% | -11 to +9 |
| 10 to 19 | 97,692 | 96,623 | -1,069 (-1.1%) | 91.7% | -10 to +7 |
| 20 to 24 | 50,507 | 49,839 | -668 (-1.3%) | 93.8% | -10 to +2 |
| 25 to 29 | 54,978 | 54,307 | -671 (-1.2%) | 94.0% | -10 to +3 |
| 30 to 39 | 114,529 | 113,735 | -794 (-0.7%) | 91.5% | -12 to +5 |
| 40 to 49 | 89,958 | 89,230 | -728 (-0.8%) | 94.0% | -9 to +5 |
| 50 to 59 | 83,070 | 82,459 | -611 (-0.7%) | 93.2% | -9 to +5 |
| 60 to 69 | 85,765 | 85,102 | -663 (-0.8%) | 95.0% | -9 to +4 |
| 70 to 79 | 46,099 | 45,699 | -400 (-0.9%) | 97.4% | -5 to +2 |
| 80 and over | 16,153 | 15,944 | -209 (-1.3%) | 99.0% | -3 to +1 |
| 18 and over | 558,527 | 554,180 | -4,347 (-0.8%) | 65.4% | -59 to +16 |
| 21 and over | 531,104 | 527,055 | -4,049 (-0.8%) | 68.4% | -50 to +18 |
| 62 and over | 128,703 | 127,655 | -1,048 (-0.8%) | 91.8% | -14 to +5 |
| 67 and over | 84,843 | 84,204 | -639 (-0.8%) | 95.4% | -7 to +3 |

**Sex**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Male | 386,380 | 383,330 | -3,050 (-0.8%) | 78.1% | -46 to +11 |
| Female | 349,326 | 345,523 | -3,803 (-1.1%) | 79.5% | -41 to +13 |

**Race and Hispanic origin**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hispanic, White | 13,594 | 13,291 | -303 (-2.2%) | 97.6% | -1 to +1 |
| Hispanic, Black | 899 | 692 | -207 (-23.0%) | 98.6% | +0 to +0 |
| Hispanic, American Indian and Alaska Native | 2,529 | 2,255 | -274 (-10.8%) | 98.8% | +0 to +0 |
| Hispanic, Asian | 704 | 511 | -193 (-27.4%) | 99.0% | +0 to +0 |
| Hispanic, Native Hawaiian and Pacific Islander | 205 | 77 | -128 (-62.4%) | 99.6% | +0 to +0 |
| Hispanic, Other race | 11,641 | 11,291 | -350 (-3.0%) | 97.8% | -2 to +1 |
| Hispanic, Two or more races | 24,231 | 23,396 | -835 (-3.4%) | 95.6% | -6 to +1 |
| Not Hispanic, White | 424,584 | 425,721 | +1,137 (+0.3%) | 77.5% | -18 to +30 |
| Not Hispanic, Black | 21,172 | 20,533 | -639 (-3.0%) | 96.2% | -6 to +1 |
| Not Hispanic, American Indian and Alaska Native | 97,047 | 96,952 | -95 (-0.1%) | 94.4% | -5 to +7 |
| Not Hispanic, Asian | 46,719 | 44,387 | -2,332 (-5.0%) | 94.2% | -8 to +3 |
| Not Hispanic, Native Hawaiian and Pacific Islander | 11,283 | 9,237 | -2,046 (-18.1%) | 96.6% | -2 to +1 |
| Not Hispanic, Other race | 5,439 | 4,862 | -577 (-10.6%) | 97.8% | -1 to +0 |
| Not Hispanic, Two or more races | 75,659 | 75,648 | -11 (-0.0%) | 94.0% | -7 to +6 |

**Workers**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Workers | 353,321 | 351,290 | -2,031 (-0.6%) | 86.7% | -30 to +5 |
| Workers 16 to 64 | 332,928 | 331,117 | -1,811 (-0.5%) | 86.7% | -27 to +6 |
| Workers 65 and over | 20,393 | 20,173 | -220 (-1.1%) | 98.2% | -2 to +1 |

**Means of transportation to work**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Car | 272,394 | 272,112 | -282 (-0.1%) | 72.2% | -31 to +34 |
| Public transit | 3,493 | 2,572 | -921 (-26.4%) | 95.4% | -5 to +1 |
| Bicycle | 2,423 | 2,019 | -404 (-16.7%) | 97.6% | -3 to +0 |
| Walked | 25,614 | 24,978 | -636 (-2.5%) | 94.6% | -8 to +3 |
| Worked from home | 34,435 | 33,872 | -563 (-1.6%) | 90.3% | -13 to +6 |

**Language spoken at home**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| English only | 585,162 | 583,987 | -1,175 (-0.2%) | 59.8% | -68 to +56 |
| Spanish | 22,437 | 21,091 | -1,346 (-6.0%) | 90.1% | -20 to +8 |
| French, Haitian, Cajun | 2,445 | 2,034 | -411 (-16.8%) | 98.2% | -1 to +0 |
| West Germanic | 2,853 | 2,540 | -313 (-11.0%) | 98.0% | -4 to +0 |
| Korean | 3,585 | 3,285 | -300 (-8.4%) | 96.6% | -5 to +1 |
| Chinese | 1,962 | 1,772 | -190 (-9.7%) | 98.4% | -2 to +1 |
| Tagalog | 17,359 | 16,245 | -1,114 (-6.4%) | 91.1% | -14 to +5 |

**Marital status**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Married | 287,653 | 286,920 | -733 (-0.3%) | 68.8% | -56 to +44 |
| Widowed | 23,680 | 22,908 | -772 (-3.3%) | 92.8% | -13 to +5 |
| Divorced or separated | 74,430 | 72,676 | -1,754 (-2.4%) | 80.3% | -38 to +13 |

**Educational attainment, age 25 and over**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| High school diploma | 259,157 | 256,872 | -2,285 (-0.9%) | 71.0% | -50 to +27 |
| Associate's degree | 44,401 | 43,660 | -741 (-1.7%) | 87.7% | -18 to +8 |
| Bachelor's degree | 97,368 | 97,003 | -365 (-0.4%) | 83.3% | -21 to +18 |
| Graduate or professional degree | 51,608 | 51,146 | -462 (-0.9%) | 88.7% | -14 to +11 |
| Doctorate | 6,380 | 6,141 | -239 (-3.7%) | 98.4% | -3 to +1 |

**School enrollment**

| Variable | Control total | Digital total | Difference | Block groups within ±10 | 5th to 95th percentile difference |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Preschool | 9,460 | 8,482 | -978 (-10.3%) | 93.8% | -11 to +2 |
| College undergraduate | 27,465 | 27,153 | -312 (-1.1%) | 88.9% | -15 to +10 |
| Graduate or professional school | 8,323 | 7,884 | -439 (-5.3%) | 96.0% | -6 to +2 |

<!-- motionworks-footer -->
---

The ACS Digital Population is published by [Motionworks](https://www.mworks.com/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). It is built with the methods behind [Popcast™ Digital Pop](https://www.mworks.com/docs/digital-pop-us/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population); read more in [Population Intelligence](https://www.mworks.com/docs/motionworks-methods/methods-population-intelligence/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population). Questions or feedback: [contact us](https://www.mworks.com/company/contact/?utm_source=github&utm_medium=referral&utm_campaign=acs-digital-population).
