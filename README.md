# l5-sod-vacation-ml — Student Academic Performance Prediction System

**Working documentation — review before the final submission.** You must be able to explain every section yourself (Rule 6: copied AI work scores zero).

## Description

A supervised machine-learning project that predicts whether a student passes or fails from four inputs: previous score, weekly study hours, attendance rate and a family-support level. The dataset is fictional, so no real student is identified. The project covers the full pipeline: research, dataset and data dictionary, cleaning, three interpreted charts, an 80/20 train/test split, a Decision Tree classifier and an honest evaluation with a confusion matrix, precision and recall.

## Features

- Self-created CSV with 163 rows, including 3 intentional duplicates and 5 missing attendance values for realistic cleaning practice.
- Complete data dictionary distinguishing target, input features and excluded identifiers.
- Data inspection and preprocessing: duplicates removed, missing attendance filled with the median, out-of-range rows removed, `family_support` encoded 0/1/2.
- Three charts, each with a written conclusion: Pass/Fail counts, attendance distribution, mean previous score by result.
- Decision Tree (`max_depth=4`) trained on 128 rows and tested on 32 rows with `random_state=42`.
- Evaluation: accuracy 0.750, confusion matrix `[[9,4],[4,15]]`, precision and recall for Fail both 0.692.
- Four real Google Colab screenshots of the executed notebook in `screenshots/`.
- Executed notebook with saved outputs: `notebooks/student_performance_executed.ipynb`.

## Technologies

Python 3 · pandas · NumPy · Matplotlib · scikit-learn · Google Colab / Jupyter.

## How to install and run

1. Open `notebooks/student_performance.ipynb` in Google Colab or a local Jupyter environment.
2. Keep `data/students.csv` beside the notebook. In Colab, either upload the CSV or use the self-contained copy `ml_notebook_colab.ipynb` that embeds it in the first code cell.
3. Run all cells from top to bottom. The notebook prints data statistics, draws the three charts, trains the model and prints the metrics.
4. Compare your output with `report/RESULTS.md` and read `report/ML_technical_report.md`.
5. To reproduce the numbers without a notebook: `python3 run_pipeline.py` (requires pandas, numpy, matplotlib and scikit-learn).

## Folder structure

```
l5-sod-vacation-ml/
  README.md
  SELF_CHECK.md
  PROGRESS_WEEK1.md
  PROGRESS_WEEK2.md
  .gitignore
  data/
    students.csv
    DATA_DICTIONARY.md
  notebooks/
    student_performance.ipynb          # runnable notebook
    student_performance_executed.ipynb # same notebook with saved Colab outputs
  screenshots/
    01_data_cleaning.png
    02_analysis_charts.png
    03_model_training.png
    04_evaluation.png
  report/
    ML_technical_report.md
    ML_REVISION_ANSWERS.md
    RESEARCH_ANSWERS_ML.md
    RESULTS.md
```

## Results at a glance

163 raw rows → 160 clean rows · 128 train / 32 test · accuracy **0.750** · Fail precision **0.692** · Fail recall **0.692** · confusion matrix `[[9,4],[4,15]]`.

## Author

Name: Birashoboka Gift Temoin · Class: L5 SOD A (World Mission High School) · Index: not provided — add from your school record · GitHub username: `busi9970-hub` · Repository link: https://github.com/busi9970-hub/l5-sod-vacation-ml
Teacher collaborator: `tedeveloper1` · Invitation date: 23/12/2026 (invitation screenshot: `screenshots/00_teacher_invitation.png`)

## Six scheduled push dates

| Push | Scheduled day | Date | Commit message(s) |
|---|---|---|---|
| 1 | Wednesday (Day 3) | 23/12/2026 | `Added student performance dataset and data dictionary`; `Added teacher collaborator invitation evidence and push plan` |
| 2 | (pushed 31/12) | 31/12/2026 — DONE | `Added clean and executed Colab notebooks with saved outputs` |
| 3 | (pushed 31/12) | 31/12/2026 — DONE | `Added ML research answers, revision answers, defence sheet and self-check` |
| 4 | Wednesday (Day 10) | 30/12/2026 — no push | — |
| 5 | Friday (Day 12) | 01/01/2027 (planned) | Student own-words rewrite and signed declaration (planned) |
| 6 | Sunday (Day 14) | 03/01/2027 (planned) | Final student-signed submission update (planned) |

Scheduled dates 25/12/2026, 27/12/2026 and 30/12/2026 had **no commits** — the work was pushed on 31/12/2026 instead. This is recorded honestly here; dates must match `git log --oneline` and must not be back-dated. Remaining planned final push: **Sun 03/01/2027 (Day 14)** for the student's own-words rewrite, index number and signed honesty declaration.

## AI-use log

| Date | Tool | What I asked | What I learned | How I wrote my own version |
|---|---|---|---|---|
| 18–23/12/2026 | OpenCode AI assistant + Google Colab | Asked AI to explain ML concepts, debug errors, run the notebook and prepare the repository | Learned the rubric, how the pipeline runs in Colab and how GitHub commits must be spread over six dates | I verified the outputs, saved real Colab screenshots, checked the commit history and wrote/checked the documentation myself |

AI may help understand a concept, explain an error or learn a technology. It may not replace your own work or be submitted as your own report. See Rule 6 and the declaration in `report/ML_technical_report.md`.

## Submission status

See `SUBMISSION_STATUS.md` in this folder for what is complete locally and what still requires your GitHub account, identity details and signature.
