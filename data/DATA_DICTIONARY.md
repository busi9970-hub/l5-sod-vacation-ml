# Data dictionary — `students.csv`

Dataset: **self-created**, generated with a fixed random seed so the experiment can be repeated. It has 163 rows: 160 base rows plus 3 exact duplicates. It deliberately contains 5 missing `attendance_rate` values so the cleaning step has real work to do. All student references are fictional; no real learner is identified.

| Column name | Description | Type | Range / values | Target or input feature |
|---|---|---|---|---|
| `student_ref` | Fictional reference used only to identify a row | text | `STU-2026-0001` … | **Excluded** — identifier, not a predictor |
| `previous_score` | Previous term score | number | 35–98 | Input feature |
| `study_hours` | Self-reported study hours per week | number | 1.1–20.0 | Input feature |
| `attendance_rate` | Share of school days attended, percent | number | 45.1–100; 5 gaps before cleaning | Input feature |
| `family_support` | Self-reported support level | category | low / medium / high | Input feature — encoded 0 / 1 / 2 |
| `final_result` | Result to predict | category | Pass / Fail | **Target** — encoded 1 / 0 |

**Why this target is useful.** It lets a school spot learners at risk early so support can be offered before examinations. Pass/Fail is a category, so this is a classification problem.

**Evidence from inspection (before cleaning).** 163 rows, 3 duplicated rows, 5 missing `attendance_rate` values. After cleaning: 160 rows, no missing values, no duplicates.

**Basic statistics after cleaning (160 rows).**

| Column | Mean | Std | Min | 25% | Median | 75% | Max |
|---|---|---|---|---|---|---|---|
| `previous_score` | 64.28 | 18.28 | 35.00 | 48.00 | 64.50 | 78.00 | 98.00 |
| `study_hours` | 10.69 | 5.56 | 1.10 | 5.88 | 10.65 | 15.62 | 20.00 |
| `attendance_rate` | 71.30 | 14.13 | 45.10 | 58.50 | 70.80 | 83.22 | 100.00 |

**Table 1.** Summary statistics of the cleaned dataset (from `run_pipeline.py` and the Colab notebook).

**Signal check.** Pass students average 71.4 in previous score and 75.2% attendance; Fail students average 52.1 and 64.7%. Both features are useful, with previous score the strongest.

**Known limitations.** Small synthetic sample with invented relationships; no motivation, health or family-income factors; `family_support` is self-reported and may be unreliable.
