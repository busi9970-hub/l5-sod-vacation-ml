# Progress report — Week 2 (Days 8–14) — PREPARED DRAFT

> Rewrite in your own words and confirm the dates and commit messages against your real GitHub history before pushing on Sunday. An unfinished task reported honestly costs less than an invented one.

| Field | Entry |
|---|---|
| Week | Week 2 (Days 8 to 14) |
| Student name, class, index | Birashoboka Gift Temoin · L5 SOD A · not provided — add from your school record |
| GitHub username | `busi9970-hub` |
| Repository link | https://github.com/busi9970-hub/l5-sod-vacation-ml |
| Dates covered (Monday–Sunday) | 28/12/2026 – 03/01/2027 |

**1. What I completed this week**
I completed the technical report following Appendix B, including chart conclusions, the confusion-matrix interpretation, two honest limitations and the AI-use log. I answered the 20 machine-learning revision questions and marked them green/yellow/red. I reorganised the repository into data, notebooks, screenshots and report folders, kept the executed Colab notebook with outputs, and checked that the README, data dictionary, self-check and results file agree with the code. I rehearsed explaining the notebook line by line and made the six scheduled pushes.

**2. What I learned**
I learned that a correct result is not enough: the teacher also checks whether I can justify each choice. Limiting the tree depth reduces overfitting, the median is a safer fill than the mean when values are skewed, and per-class precision and recall tell a more useful story than accuracy on an imbalanced dataset. Writing the report forced me to connect each chart to a decision.

**3. What challenged me**
The hardest part was explaining precision and recall without mixing them up, and writing limitations that are honest rather than vague. Matching the progress report to the real commit history also needed care, because the teacher compares the two.

**4. How I solved the challenges**
I wrote both metrics as questions — precision "of those flagged, how many were right?", recall "of the real cases, how many did we find?" — and applied them to our matrix `[[9,4],[4,15]]`. For limitations I used concrete facts about our own dataset (160 synthetic rows, missing motivation and health factors). I checked `git log --oneline` before filling the push table so the dates and messages match.

**5. What I will work on next**
I will prepare the presentation and defence: demonstrate the notebook running, explain why I chose a Decision Tree and why duplicates were removed, and practise making a small live change such as changing `test_size`. I will also reread my yellow and red revision answers before the national examination.

**6. Link to my GitHub repository**
https://github.com/busi9970-hub/l5-sod-vacation-ml

**7. Screenshots or other evidence**
- `screenshots/01_data_cleaning.png` — inspection and cleaning output.
- `screenshots/02_analysis_charts.png` — the three interpreted charts.
- `screenshots/03_model_training.png` — features, target and 128/32 split.
- `screenshots/04_evaluation.png` — accuracy, confusion matrix, precision and recall.
- `notebooks/student_performance_executed.ipynb` — executed notebook with saved outputs.
- `report/handwritten/handwritten_page_1.jpg` to `handwritten_page_5.jpg` — five photographed handwritten pages from 31/12/2026, embedded in `report/ML_technical_report.md` Appendix A without editing.

**Evidence of the weekly pushes** (copy the real dates and messages from `git log --oneline`)

| Push | Date | What was pushed | Commit messages |
|---|---|---|---|
| Wednesday | 30/12/2026 | No push on this date | — |
| Thursday | 31/12/2026 | Technical report (pushed Wed 23/12), plus notebooks and documentation | `Added clean and executed Colab notebooks with saved outputs`; `Added ML research answers, revision answers, defence sheet and self-check` |
| Friday / Sunday | 01/01/2027 / 03/01/2027 (planned) | Student's own-words rewrite and signed declaration | (planned) |

**Final checklist:** notebook runs without errors · README and report up to date · six pushes on the scheduled dates · two progress reports match history · teacher is a collaborator · screenshots saved · honesty declaration signed by me · I can explain every line and make a small change on request.
