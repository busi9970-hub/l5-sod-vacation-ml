# Progress report — Week 1 (Days 1–7) — PREPARED DRAFT

> Rewrite in your own words and confirm the dates and commit messages against your real GitHub history before pushing on Sunday. An unfinished task reported honestly costs less than an invented one.

| Field | Entry |
|---|---|
| Week | Week 1 (Days 1 to 7) |
| Student name, class, index | Birashoboka Gift Temoin · L5 SOD A · not provided — add from your school record |
| GitHub username | `busi9970-hub` |
| Repository link | https://github.com/busi9970-hub/l5-sod-vacation-ml |
| Dates covered (Monday–Sunday) | 21/12/2026 – 27/12/2026 |

**1. What I completed this week**
I researched machine-learning concepts and wrote five answers with sources. I created a self-contained fictional dataset of 163 rows and a data dictionary that identifies `final_result` as the target and `student_ref` as an excluded identifier. I inspected the data, removed 3 duplicates, filled 5 missing attendance values with the median, removed out-of-range rows and encoded `family_support` as 0/1/2. I produced and interpreted three charts, then trained a shallow Decision Tree on an 80/20 split and computed accuracy, a confusion matrix, precision and recall for the Fail class. The notebook was executed in Google Colab and four real screenshots were saved.

**2. What I learned**
I learned that classification predicts a category while regression predicts a number, why a held-out test set is needed to detect overfitting, how a Decision Tree asks yes/no questions, and why accuracy alone can hide poor performance on a minority class. Precision answers "of the students we flagged, how many really failed?" while recall answers "of the real failing students, how many did we find?".

**3. What challenged me**
The `family_support` column was text and scikit-learn needs numbers. Five attendance values were missing and three rows were exact duplicates. The notebook also expected `students.csv` on a specific path, which is not the default when opened in Colab.

**4. How I solved the challenges**
I mapped support levels to 0/1/2 and documented the mapping in the data dictionary. I filled the attendance gaps with the median and removed duplicates with `drop_duplicates()`. For Colab I embedded the CSV in the first code cell so the notebook runs from top to bottom without errors.

**5. What I will work on next**
In Week 2 I will finish the technical report, answer the 20 revision questions, complete the progress reports, keep the scheduled pushes, and rehearse the live explanation of every notebook cell.

**6. Link to my GitHub repository**
https://github.com/busi9970-hub/l5-sod-vacation-ml

**7. Screenshots or other evidence**
- `screenshots/01_data_cleaning.png` — shape, column types, missing values, duplicates and statistics.
- `screenshots/02_analysis_charts.png` — the three charts with their output.
- `screenshots/03_model_training.png` — features, target and the 128/32 train/test split.
- `screenshots/04_evaluation.png` — accuracy 0.750, matrix `[[9,4],[4,15]]`, precision/recall 0.692.
- `notebooks/student_performance_executed.ipynb` — Colab notebook with saved outputs.

**Evidence of the weekly pushes** (copy the real dates and messages from `git log --oneline`)

| Push | Date | What was pushed | Commit messages |
|---|---|---|---|
| Wednesday | 23/12/2026 | Dataset, data dictionary, README, `.gitignore`, push plan and collaborator-invitation screenshot | `Added student performance dataset and data dictionary`; `Added teacher collaborator invitation evidence and push plan` |
| Friday | 25/12/2026 | No push on this date | — |
| Sunday | 27/12/2026 | No push on this date | — |
| Thursday | 31/12/2026 | Clean and executed notebooks; research, revision and defence answers; self-check | `Added clean and executed Colab notebooks with saved outputs`; `Added ML research answers, revision answers, defence sheet and self-check` |

**Check before pushing:** seven items answered in my own words · repo link opens in a private window · screenshots listed · report pushed on Sunday · text matches the commit history.
