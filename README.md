# New York State Test Results Analysis

## Who took the test?

**P.S. 183 Robert L. Stevenson · Manhattan · Grades 3–5 · 2016–2019 and 2021**

In 2021, 155 of 172 English language arts (ELA) test takers at P.S. 183 reached Level 3 or 4. The school led District 2 by **5.6 percentage points** among test takers. Participation differed by **27.4 points**. How much can that comparison tell us about everyone enrolled?

![ELA participation and proficiency at P.S. 183 and District 2 in 2021](docs/preview.png)

**[Download the interactive report](https://github.com/crystalw0810/New-York-State-Test-Results-Analysis/raw/refs/heads/main/docs/index.html)** · [Aggregate counts](data/counts.csv) · [Computed results](results/summary.csv) · [Source notes](data/README.md)

Open the downloaded HTML file in a browser. The report works offline. Switch between ELA and math, inspect the denominators and change assumptions about students who did not test.

## A school comparison depends on who sits the exam

| 2021 assessment | Population | Tested / enrolled | Participation | Level 3–4 / tested | Proficiency |
|---|---|---:|---:|---:|---:|
| ELA | P.S. 183 | 172 / 228 | 75.4% | 155 / 172 | 90.1% |
| ELA | District 2 | 3,865 / 8,050 | 48.0% | 3,266 / 3,865 | 84.5% |
| Math | P.S. 183 | 174 / 228 | 76.3% | 153 / 174 | 87.9% |
| Math | District 2 | 3,928 / 8,041 | 48.8% | 3,149 / 3,928 | 80.2% |

The district includes P.S. 183. Each row pools counts within one subject across the same three grades. Subjects have separate denominators. The workbooks cannot identify which children took both exams.

### How robust is the comparison?

Let **E** be enrollment, **T** tested and **P** proficient. If a fraction **q** of untested students would have reached Level 3 or 4, the hypothetical all-enrolled rate is **(P + q × (E − T)) / E**. Setting q to 0 and 1 gives the widest possible range under this model.

| Population | ELA range | Math range |
|---|---:|---:|
| P.S. 183 | 68.0–92.5% | 67.1–90.8% |
| District 2 | 40.6–92.6% | 39.2–90.3% |

The ranges describe missing outcomes. They are not confidence intervals. The report keeps the school inside the district by applying separate assumptions to the school and the remainder of the district.

**Try a reversal.** Set the school slider to 50% and the rest of District 2 to 80% for ELA. The school reaches 80.3% and the district reaches 82.0%. The observed ranking can reverse under these assumptions. The data do not tell us whether these assumptions are plausible.

### A perfect score with nine outcomes missing

All six economically disadvantaged third graders who took ELA at P.S. 183 met the standard in 2021. The group had 15 enrolled students. One changed outcome among the six would move the observed rate by 16.7 points. An educator considering reading support would need additional evidence about the nine children who did not test.

The original presentation also showed a fifth-grade economic-status comparison. Both 2021 subgroup proficiency cells are unavailable in the source workbook. This analysis withdraws that comparison and preserves the blanks.

### What changed over time?

Among ELA test takers, the school–district gap was 14.1 points in 2019 and 5.6 points in 2021. The archive contains no 2020 observation. Different cohorts, test conditions and participation can all affect a comparison across years. These snapshots cannot identify student growth, school effectiveness or a pandemic effect.

## Reproduce the study

From the repository root, with Python 3.10+ and no required packages:

```bash
python3 build.py
python3 -m unittest discover -s tests
```

The build reads 120 aggregate rows and regenerates 20 pooled estimates in `results/summary.csv` plus the standalone HTML report from `template.html`. To check both subjects and slider endpoints with Node.js, run `node tests/report.cjs`. The included GitHub Actions workflow checks reproducibility on pushes and pull requests.

Optional steps for readers with the original archive or those regenerating the README figure:

```bash
python3 -m pip install -r requirements-optional.txt
python3 extract.py "/path/to/A1 New York State Test Results.zip"
python3 build.py
python3 preview.py
```

## Credits and scope

The original collaborative class presentation was prepared by **Yingxuan Wang and Shiyao Wei** for a simulated education reporting assignment. The original work compared participation, proficiency and student groups. This retrospective, AI-assisted reconstruction adds Python extraction, pooled comparisons, suppression checks, sensitivity analysis and an interactive report. It makes no claim of employment by NYC Public Schools or individual authorship of the group project.

Only the analysis-specific aggregate counts are included. The original archive, slides and unrelated datasets are excluded. No individual student records are used.
