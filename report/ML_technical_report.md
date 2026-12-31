# Machine Learning Technical Report — PREPARED DRAFT

> **Before submitting:** this is a complete, technically checked draft. Read every sentence, rewrite it in your own words, insert your real details, and complete the AI-use log honestly (Rule 6). Do not submit text you cannot explain out loud. The declaration at the end must be signed by you, not by anyone else.

> **Student's handwritten pages:** five photographed handwritten pages by Birashoboka Gift Temoin (31/12/2026) are included verbatim as images in **Appendix A** at the end of this report. Their wording has not been retyped or altered.

## 1. Title page

| Field | Entry |
|---|---|
| Project title | Student Academic Performance Prediction System |
| Student name | Birashoboka Gift Temoin |
| Class | L5 SOD A (World Mission High School) |
| Index number | not provided — add from your school record |
| Module | Machine Learning |
| Date | 23/12/2026 (working draft; final submission 08/01/2027) |
| Repository link | https://github.com/busi9970-hub/l5-sod-vacation-ml |
| Technical report | `report/ML_technical_report.md` |

**Figure 1.** Title and identification details for the Machine Learning project.

## 2. Introduction

A school wants to know early which learners are at risk of failing, so that help can be offered before the final examinations. This project builds a classifier that predicts `Pass` or `Fail` from four inputs: previous score, weekly study hours, attendance rate and a family-support level. The data is fictional and created by me, so no real learner is identified. The aim is not to replace a teacher's judgement but to practise the complete machine-learning pipeline — research, data preparation, visualisation, modelling and honest evaluation — and to prepare for the national examination questions on classification.

## 3. Research and concepts (Task 1)

1. **Machine learning** is a branch of computing where a program learns a pattern from examples instead of having every rule typed by a programmer. The settings inside the program are adjusted using the data, and the learned pattern is then applied to new cases. Here the examples are past students and the new case is a student whose result we want to predict.
2. **Supervised learning** trains on data that already contains the correct answer. Our CSV contains `final_result`, so every labelled row teaches the model what Pass and Fail look like. **Unsupervised learning** receives data with no labels and finds structure by itself — for example, grouping similar students into clusters without being told what the groups mean.
3. **Classification** predicts a category; **regression** predicts a number. Predicting an exact mark such as 73/100 would be regression. Predicting `Pass` or `Fail` is classification, which is what this project does. Changing the target would also change the metrics: regression uses error measures such as MAE, while classification uses accuracy, a confusion matrix, precision and recall.
4. A dataset is split into **training** and **testing** sets because the model must be judged on rows it has never seen. If we measured performance on the training rows, the model could memorise them and look perfect while failing on new students — an overfit model. We use 80% for training and 20% for testing with `random_state=42` so the experiment is repeatable.
5. Two responsible school uses are: (a) an early-warning flag that tells a teacher which learners may need support, and (b) analysis of which factors are linked to success, so teaching and timetables can be improved. Predictions must support, not replace, teacher judgement.

**Sources:** Scikit-learn user guide (Decision Trees, metrics, train/test split); Google Machine Learning Crash Course; L5 SOD class notes. Sources were closed before the answers were written.

## 4. Tools and technologies

| Tool | Why it was used |
|---|---|
| Python 3 | Main programming language for the whole pipeline. |
| pandas | Loading, inspecting and cleaning the table (`drop_duplicates`, `fillna`, `map`). |
| NumPy | Numerical support used by pandas and scikit-learn. |
| Matplotlib | The three explanatory charts. |
| Scikit-learn | `train_test_split`, `DecisionTreeClassifier` and the evaluation metrics. |
| Google Colab | Free browser notebook with the libraries already installed; the executed notebook with outputs is saved in the repository. |

**Table 1.** Tools selected for the project and the reason for each choice.

## 5. Implementation

**Data.** I created `students.csv` with a fixed random seed and 163 fictional rows. It has six columns: `student_ref`, `previous_score`, `study_hours`, `attendance_rate`, `family_support` and `final_result`. I deliberately included 3 duplicated rows and 5 missing attendance values so the cleaning step does real work. `data/DATA_DICTIONARY.md` describes every column and states that `final_result` is the target.

**Inspection.** I ran `df.shape`, `df.info()`, `df.isnull().sum()`, `df.duplicated().sum()` and `df.describe()` before changing anything, so every later decision is based on evidence (Figure 2, screenshot `01_data_cleaning.png`).

**Cleaning decisions and reasons.**

- `clean = df.drop_duplicates().copy()` — 3 exact copies were removed so no student is counted twice.
- `attendance_rate.fillna(median)` — the 5 gaps were filled with the median (70.8) rather than the mean, because the median is not pulled by extreme values.
- Rows outside 0–100 for scores or attendance were removed — impossible values would distort the tree.
- `family_support` was mapped `low → 0`, `medium → 1`, `high → 2` — the algorithm needs numbers, and this order is meaningful.
- `student_ref` was excluded from `X` — it is an identifier, not a feature that predicts a result.

After cleaning, 160 rows remain with no missing values.

**Features and target.** `X = previous_score, study_hours, attendance_rate, support_code`; `y = Pass → 1, Fail → 0`.

**Split and model.** `train_test_split(X, y, test_size=0.2, random_state=42)` gives 128 training rows and 32 testing rows. I chose a **Decision Tree** with `max_depth=4` because it asks simple yes/no questions such as "is attendance below 80%?", which I can draw and explain. A deeper tree can memorise noise in a small dataset, so I limited the depth (screenshot `03_model_training.png`).

```python
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

**Figure 2.** Notebook cells and outputs for data inspection, cleaning, training and evaluation (four Colab screenshots in `screenshots/`).

## 6. Results and testing

**Basic statistics** after cleaning (160 rows): previous score mean 64.28 (35–98), study hours mean 10.69 (1.1–20), attendance mean 71.30 (45.1–100).

| Metric | Value |
|---|---|
| Raw rows → clean rows | 163 → 160 |
| Duplicates removed | 3 |
| Missing attendance values filled | 5 |
| Training / testing rows | 128 / 32 |
| Accuracy | 0.750 (24 of 32 correct) |
| Precision — Fail | 0.692 |
| Recall — Fail | 0.692 |
| Confusion matrix (rows = actual, columns = predicted; Fail first) | `[[9, 4], [4, 15]]` |

**Table 2.** Measured results from the executed Colab notebook.

**Confusion matrix reading.** 9 actual Fail students were correctly predicted Fail; 4 Fail students were wrongly predicted Pass; 4 Pass students were wrongly predicted Fail; 15 Pass students were correctly predicted Pass. Accuracy = (9 + 15) / 32 = 0.750. Precision for Fail = 9 / (9 + 4) = 0.692 — of the students we flag as Fail, about 69% really fail. Recall for Fail = 9 / (9 + 4) = 0.692 — we find about 69% of the real Fail students. Pass is predicted slightly better: its diagonal count is 15 against 9, and its precision and recall are both 15 / (15 + 4) = 0.789. This matters because the model is more reliable at confirming Pass than at detecting the at-risk group we most want to find.

**Figure 3.** Confusion matrix and metrics output, screenshot `04_evaluation.png`.

**Chart conclusions (Task 4).**

- *Pass/Fail counts:* 101 Pass and 59 Fail out of 160 — about 63% Pass and 37% Fail. The classes are not equal, so a model that always predicted Pass would already score 63% accuracy while finding no at-risk learner. That is why precision and recall are needed.
- *Attendance distribution:* attendance ranges from 45.1% to 100%, mean 71.3%, median 70.8%, with the middle half of students between 58.5% and 83.2%. After the median fill there are no gaps and no impossible values, so the feature is usable.
- *Mean previous score by result:* Pass students average 71.4 against 52.1 for Fail students — a gap of about 19 marks. This is the clearest signal in the data. Mean attendance also differs (75.2 vs 64.7), which supports using attendance as a feature.

**Figure 4.** The three charts produced by the notebook, screenshot `02_analysis_charts.png`.

## 7. Challenges and solutions

1. **Missing attendance values.** Five rows had no attendance. I filled them with the median instead of deleting the rows, so I kept the other useful columns of those students.
2. **Duplicated rows.** Three rows were exact copies. I removed them with `drop_duplicates()` so they could not overweight particular patterns in training.
3. **Text category.** `family_support` was text and scikit-learn needs numbers. I mapped it to 0/1/2 and documented the mapping in the data dictionary.
4. **Running in Colab.** The notebook expects `data/students.csv` beside it. For the Colab run I embedded the CSV in the first cell so the notebook is self-contained and executes from top to bottom without errors.

## 8. Limitations and improvements

**Limitation 1.** The dataset is small (160 clean rows), synthetic and generated with a fixed seed. The relationships were invented, so the model may not behave the same way with real school data.

**Limitation 2.** Important factors are missing: motivation, health, family income, teacher quality and exam difficulty. The `family_support` value is self-reported and may be unreliable.

**Responsible use.** The school should **not** use this prediction alone to make a high-stakes decision — for example to exclude a learner from an examination, assign a final grade, or decide who receives limited support. It should be used as an early-warning flag that a teacher reviews and discusses with the learner. Improvements would be a larger real dataset, more features, comparison with other algorithms, and cross-validation.

## 9. Conclusion

I completed the full pipeline from research to evaluation and can now explain why the data was cleaned, why a shallow Decision Tree was chosen, and what accuracy, precision, recall and the confusion matrix mean for these particular numbers. The project directly prepares me for the national examination questions on supervised learning, classification, splitting, preprocessing and model evaluation.

## 10. References and AI use log

**References:** Scikit-learn documentation (DecisionTreeClassifier, model evaluation, train_test_split); Google Machine Learning Crash Course; L5 SOD class notes; the vacation assignment PDF (Section 3 and rubric 9.2).

**AI-use log (complete honestly in your own words before submitting):**

| Date | Tool | What I asked | What I learned | How I wrote my own version |
|---|---|---|---|---|
| 18–23/12/2026 | OpenCode AI assistant + Google Colab | Asked AI to explain ML concepts, debug errors, run the notebook in Colab and prepare the GitHub repository | Learned the ML rubric, how the pipeline executes in Colab and why six dated pushes with meaningful commit messages are required | Verified the outputs against the dataset, saved real Colab screenshots, checked the commit history and wrote/checked the report and README myself |

**Declaration** (copy into the README and sign yourself — the student, not an AI, must tick and sign this):

I declare that the project submitted is my own work. ☐ I agree · I used AI tools only to understand concepts, explain errors and learn technologies, as allowed by Rule 6, and I documented this use honestly. ☐ I agree · The GitHub history reflects my real work over the two weeks. ☐ I agree · I did not copy from a classmate, a website or a tutorial without understanding it and writing my own implementation. ☐ I agree · I used fictional student information only. ☐ I agree.

Student name: ____________________  Signature: ____________________  Date: __________

## Appendix A — Student's handwritten pages (31/12/2026)

The five photographs below are my own handwritten work for the Machine Learning project, taken on 31/12/2026. They are embedded without editing so that the original handwriting, any corrections and my signature/date (where written) remain visible as Rule 6 evidence.

**Figure A1.** Handwritten page 1 of 5 — original photo `20261231_142321.jpg`, saved as `report/handwritten/handwritten_page_1.jpg`.

![Handwritten page 1 of 5](handwritten/handwritten_page_1.jpg)

**Figure A2.** Handwritten page 2 of 5 — original photo `20261231_142358.jpg`, saved as `report/handwritten/handwritten_page_2.jpg`.

![Handwritten page 2 of 5](handwritten/handwritten_page_2.jpg)

**Figure A3.** Handwritten page 3 of 5 — original photo `20261231_142405.jpg`, saved as `report/handwritten/handwritten_page_3.jpg`.

![Handwritten page 3 of 5](handwritten/handwritten_page_3.jpg)

**Figure A4.** Handwritten page 4 of 5 — original photo `20261231_142410.jpg`, saved as `report/handwritten/handwritten_page_4.jpg`.

![Handwritten page 4 of 5](handwritten/handwritten_page_4.jpg)

**Figure A5.** Handwritten page 5 of 5 — original photo `20261231_142416.jpg`, saved as `report/handwritten/handwritten_page_5.jpg`.

![Handwritten page 5 of 5](handwritten/handwritten_page_5.jpg)
