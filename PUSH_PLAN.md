# ML GitHub push plan — six scheduled pushes

**Push 1 of 6 is done (Wednesday 23/12/2026).** Remaining pushes are planned; fill the real date after each push. This plan keeps the history genuine: each push adds a small logical group of files with a meaningful message. Do not upload the whole folder at once — the assignment explicitly gives no GitHub marks for a bulk upload.

Repository: `l5-sod-vacation-ml` · owner: `busi9970-hub` · link: https://github.com/busi9970-hub/l5-sod-vacation-ml · collaborator invited on 23/12/2026: `tedeveloper1` (pending acceptance).

> **Date check needed:** the PDF says "Day 3 = Wednesday, Day 5 = Friday, Day 7 = Sunday, Day 10 = Wednesday, Day 12 = Friday, Day 14 = Sunday", but its cover gives issued 18/12/2026 and final submission 8/1/2027 (a Friday), which does not line up exactly with a 14-day Sunday ending. Confirm the real Day 1 date with the teacher before filling the date column.

| Push | Required day | Date (confirm) | Files to add | Commit message |
|---|---|---|---|---|
| 1 | Wednesday, Day 3 | **23/12/2026 — DONE** | `.gitignore`, `README.md`, `data/students.csv`, `data/DATA_DICTIONARY.md`, `PUSH_PLAN.md`, `screenshots/00_teacher_invitation.png` | `Added student performance dataset and data dictionary`; `Added teacher collaborator invitation evidence and push plan`; `Updated author details and Wednesday push evidence` |
| 2 | Friday, Day 5 | 25/12/2026 (planned) | `notebooks/student_performance.ipynb` (`run_pipeline.py` and `report/RESULTS.md` already pushed on Wed 23/12) | `Implemented data cleaning, charts and decision tree pipeline` |
| 3 | Sunday, Day 7 | 27/12/2026 (planned) | `PROGRESS_WEEK1.md`, `report/RESEARCH_ANSWERS_ML.md` (`screenshots/01–04.png` already pushed on Wed 23/12) | `Added Colab screenshots, research answers and week 1 progress report` |
| 4 | Wednesday, Day 10 | 30/12/2026 (planned) | `report/ML_technical_report.md` | `Wrote machine learning technical report` |
| 5 | Friday, Day 12 | 01/01/2027 (planned) | `report/ML_REVISION_ANSWERS.md`, `report/ML_DEFENCE_SHEET.md`, `SELF_CHECK.md` | `Added revision answers, defence sheet and self-check` |
| 6 | Sunday, Day 14 | 03/01/2027 (planned) | `notebooks/student_performance_executed.ipynb`, `PROGRESS_WEEK2.md`, `SUBMISSION_STATUS.md`, updated `README.md` (signed declaration, real dates) | `Added executed notebook, week 2 progress report and final documentation` |

## Commands for each push day

Run these in `/home/temoin/Desktop/Vacation work/ML_Project` on the correct day. Replace `<date>` with the real date after confirming it.

```bash
# Push 1 — Wednesday Day 3
git add .gitignore README.md data/students.csv data/DATA_DICTIONARY.md
git commit -m "Added student performance dataset and data dictionary"
git push
```

```bash
# Push 2 — Friday Day 5
git add notebooks/student_performance.ipynb run_pipeline.py report/RESULTS.md
git commit -m "Implemented data cleaning, charts and decision tree pipeline"
git push
```

```bash
# Push 3 — Sunday Day 7
git add screenshots PROGRESS_WEEK1.md report/RESEARCH_ANSWERS_ML.md
git commit -m "Added Colab screenshots, research answers and week 1 progress report"
git push
```

```bash
# Push 4 — Wednesday Day 10
git add report/ML_technical_report.md
git commit -m "Wrote machine learning technical report"
git push
```

```bash
# Push 5 — Friday Day 12
git add report/ML_REVISION_ANSWERS.md report/ML_DEFENCE_SHEET.md SELF_CHECK.md
git commit -m "Added revision answers, defence sheet and self-check"
git push
```

```bash
# Push 6 — Sunday Day 14
git add notebooks/student_performance_executed.ipynb PROGRESS_WEEK2.md SUBMISSION_STATUS.md README.md
git commit -m "Added executed notebook, week 2 progress report and final documentation"
git push
```

After every push, open GitHub and confirm the newest commit shows that day's date, then take a screenshot for the Sunday progress report. Fill the real dates and commit messages into `README.md` and the progress reports — the teacher compares the written report with `git log --oneline`.

## Day 1 setup (before Push 1)

1. Create the public repository `l5-sod-vacation-ml` with a README.
2. Add `tedeveloper1` as a collaborator and keep the invitation screenshot.
3. Connect the local folder: `git remote add origin https://github.com/<username>/l5-sod-vacation-ml.git` and `git branch -M main`.
4. Rewrite every draft document in your own words, fill your identity fields and complete the AI-use log; the honesty declaration must be signed by you before Push 6.
