# Data provenance

The frozen extract comes from the original class archive, dated December 2021. The reporting prompt supplied prepared data. The links below identify the source institutions listed in the original work. The analysis uses archived workbooks rather than live downloads.

- [NYC Public Schools test results](https://infohub.nyced.org/reports/academics/test-results)
- [NYC Open Data](https://opendata.cityofnewyork.us/)
- [New York State education data](https://data.nysed.gov/)

## Extraction map

| Period | Workbook in archive | Selection |
|---|---|---|
| 2016–2019 | school-{ela,math}-results-2013-2019-(public).xlsx | DBN 02M183, All and Econ Status tabs |
| 2016–2019 | district-{ela,math}-results-2013-2019-(public).xlsx | District 2, All tab |
| 2021 | NYS DATA/3-8_ELA_AND_MATH_RESEARCHER_FILE_2021.xlsx | PS 183 Steveson and NYC DISTRICT#2 tabs (original names) |

The 2021 extract was checked against all 24 corresponding rows in the archive's separate statewide researcher file under the 2021 Data directory. BEDS codes are 310200010183 and 310200010000. Group codes are 01, 15 and 16 for the school and 01 for the district. The archive contains no 2020 test data.

## counts.csv

One row per year, subject, grade, reporting unit and group. Each subject-year has twelve rows, covering three grades with four rows per grade.

- **year** is the school-year ending year. **subject** is English language arts (ELA) or Math. **grade** is 3, 4 or 5.
- **unit** is school or district. District counts include the school.
- **group** is all students, economically disadvantaged (ED) or not economically disadvantaged (non-ED). Subgroup rows are only used for separate school-level displays. Never sum them with the all-student rows.
- **enrolled** is total enrollment for that assessment. The historical workbooks do not provide this field.
- **tested** is the number tested. **proficient** is the published Level 3+4 count or the sum of Level 3 and Level 4 counts. Blank outcomes preserve unavailable or suppressed values. No subtraction is used to reconstruct them.

## summary.csv

In the results directory, each row pools grades 3–5 using all-student counts. Proficiency uses the number tested as denominator. Participation and sensitivity limits use enrollment and are available only in 2021. Rates are percentages from 0 to 100, rounded to four decimals in the CSV. Figures display one decimal. Differences use unrounded or four-decimal rates.

The small subgroup tables are descriptive. No significance tests or individual-level models are supported by this design. The data cannot establish why students missed testing. A useful follow-up would compare participation against pre-test achievement using appropriately authorized linked data.
