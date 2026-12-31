# ML self-check before submission (Section 3.9 / 10.4)

Ticks below describe the current local folder only. Anything depending on your GitHub account, identity or signature is deliberately left unchecked.

## Complete in this folder

- [x] Notebook runs from top to bottom without an error — verified in Google Colab; executed copy with outputs saved as `notebooks/student_performance_executed.ipynb`.
- [x] Each code block has an explanation before it.
- [x] Choice of algorithm is justified (shallow Decision Tree, `max_depth=4`) and the confusion matrix is interpreted.
- [x] Accuracy, precision and recall are explained for **this** data, including why Pass is slightly better predicted.
- [x] Cleaning decisions are explained (3 duplicates removed, 5 attendance gaps filled with the median, out-of-range rows removed, support encoded 0/1/2, identifier excluded).
- [x] Three charts each have a written conclusion using real numbers.
- [x] Four real Colab screenshots are in `screenshots/` and each has a caption in `RESULTS.md` and the technical report.
- [x] Data dictionary is complete and states target vs input features.
- [x] Two limitations and a situation where the school should not rely on the model are in the report.
- [x] 20 revision questions have model answers and a green/yellow/red self-assessment table.
- [x] Report follows the 10 sections of Appendix B, with captions for every figure and table.
- [x] `.gitignore` is present.

## Still requires you (cannot be done for you)

- [ ] Rewrite every document in your own words so you can explain it without notes (Rule 6).
- [ ] Fill your name, class, index number, GitHub username, repo link and dates.
- [ ] Complete the AI-use log honestly in the report and README.
- [ ] Sign the honesty declaration yourself — an AI cannot sign it for you.
- [ ] Create the GitHub repo, invite `tedeveloper1`, and make the six dated pushes with meaningful commit messages.
- [ ] Fill the push-evidence tables from the real `git log --oneline`.
- [ ] Re-run the notebook yourself once so you can demonstrate it live.
- [ ] Mark your own revision answers and reread yellow/red answers.

**Reference facts to be able to explain:** accuracy 0.750 (24/32), confusion matrix `[[9,4],[4,15]]`, precision (Fail) 0.692, recall (Fail) 0.692, Pass precision/recall 0.789, 3 duplicates removed, 5 missing attendance values filled, 128 training / 32 testing rows, class counts 101 Pass / 59 Fail.

See `report/ML_DEFENCE_SHEET.md` for the live-defence questions and `SUBMISSION_STATUS.md` for the full status.
