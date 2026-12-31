# Machine Learning — 20 revision questions (Section 8.2)

**Study material — PREPARED DRAFT.** Answer the questions first without looking, then compare with these model answers, then mark yourself honestly using the green/yellow/red table at the end. Rewrite any answer you cannot explain in your own words.

**Student's handwritten work (31/12/2026):** five photographed handwritten pages are included verbatim in `report/ML_technical_report.md` → Appendix A (`report/handwritten/handwritten_page_1.jpg` to `handwritten_page_5.jpg`).

## Theoretical questions (10)

**T1. Define machine learning in your own words. [Basic]**
Machine learning is a way of building a program that learns a pattern from examples instead of a programmer writing every rule. The program changes its internal settings using the data, then uses the learned pattern on new, unseen cases. In this project the examples are past students and the new case is a student whose result we want to predict.

**T2. Supervised vs unsupervised learning, with one example of each. [Basic]**
Supervised learning uses labelled data — every row already carries the correct answer. Example: our CSV has `final_result`, so the model learns Pass/Fail from labelled students. Unsupervised learning uses data without labels and finds structure by itself. Example: grouping students into clusters by study hours and attendance without being told what the groups mean.

**T3. Classification vs regression. An exact mark (73/100) vs Pass/Fail. [Basic]**
Regression predicts a number (73/100); classification predicts a category (Pass/Fail). Predicting an exact mark is regression. If we instead predict Pass or Fail, the target becomes a category, so we use a classifier and classification metrics such as accuracy, confusion matrix, precision and recall rather than a numeric error such as MAE. The model choice changes too.

**T4. Why split into training and testing sets? What problem does this prevent? [Intermediate]**
The model must be judged on rows it never saw during training. Testing on the same rows used for training lets the model memorise them and report a perfect score while failing on new students. The split prevents this overfitting and gives an honest estimate of performance. We use 80/20 with `random_state=42` so the result is repeatable.

**T5. Target variable and input features in your dataset, with one example of each. [Basic]**
The target is `final_result` (Pass or Fail) — for example `Pass`. Input features are `previous_score` (e.g. 79), `study_hours` (e.g. 6.8), `attendance_rate` (e.g. 88.7) and the encoded `support_code` (0/1/2). `student_ref` is excluded because it is only an identifier.

**T6. Three classification algorithms available in scikit-learn. [Intermediate]**
Decision Tree Classifier, K-Nearest Neighbours Classifier and Logistic Regression. Others include Random Forest, Support Vector Classifier and Gaussian Naive Bayes.

**T7. What does accuracy measure and how is it calculated? [Basic]**
Accuracy is the share of predictions that are correct: `(TP + TN) / total predictions`. In our run, (9 + 15) / 32 = 0.750, so 24 of 32 test students were predicted correctly.

**T8. Four parts of a confusion matrix for the class Fail. [Intermediate]**
Taking Fail as the positive class:
- **True Positive (TP):** actual Fail predicted Fail — 9 in our matrix.
- **False Negative (FN):** actual Fail predicted Pass — 4 in our matrix (a missed at-risk student).
- **False Positive (FP):** actual Pass predicted Fail — 4 in our matrix (a false alarm).
- **True Negative (TN):** actual Pass predicted Pass — 15 in our matrix.

The matrix is `[[9,4],[4,15]]` with rows = actual and columns = predicted, Fail first.

**T9. Precision vs recall; a school case where recall matters more. [Advanced]**
Precision = `TP / (TP + FP)` — of those the model flagged, how many really are positive. Recall = `TP / (TP + FN)` — of all the real positives, how many the model found. In a school, high recall matters more when flagging learners at risk of failing: falsely flagging a passing student (FP) only costs a teacher's check, but missing a failing student (FN) means no support arrives. We would accept more false alarms to catch more at-risk learners.

**T10. What is overfitting? Two signs and one way to reduce it. [Advanced]**
Overfitting is when the model learns the training data too well, including its noise, and fails on new data. Signs: (1) training accuracy is much higher than testing accuracy; (2) the decision tree is very deep with many tiny branches fitting individual rows. Ways to reduce it: limit `max_depth` / prune the tree (as we did with `max_depth=4`), collect more data, or use cross-validation.

## Short-answer questions (5)

**S1. Step by step, how a Decision Tree predicts for a new student. [Intermediate]**
Start at the root with the feature that best separates the classes, e.g. "previous_score ≤ 55?". Send the student down the yes or no branch. At the next node ask another question, e.g. "attendance_rate ≤ 65?". Continue until reaching a leaf. The leaf stores the majority class of the training rows that landed there, and that class (Pass or Fail) is the prediction. Alternatively, KNN measures distance from the new student to all training rows, takes the k closest, and predicts the majority class among them.

**S2. Three ways ML can help an educational institution. [Basic]**
1. Early warning: flag learners at risk so teachers can support them before exams.
2. Personalised practice: recommend questions or revision topics based on a learner's weak areas.
3. Planning: analyse which factors (attendance, study time) are linked to success, so timetables and teaching methods can be adjusted.

**S3. Why preprocessing is necessary; two problems if skipped. [Intermediate]**
Models expect numbers, no missing values and consistent data. If preprocessing is skipped: (1) `family_support` is text, so scikit-learn raises an error; (2) missing attendance values cause errors or silently distort calculations; also duplicates overweight certain students and impossible values distort the tree. We mapped text to 0/1/2, filled 5 gaps with the median, removed 3 duplicates and removed out-of-range values.

**S4. 90% pass, model predicts all Pass, accuracy 90% — why misleading? [Advanced]**
The 90% accuracy comes entirely from the majority class; the model identifies no failing student at all, so it is useless for the actual purpose. Report the confusion matrix, per-class precision and recall, and F1 (or balanced accuracy). For the Fail class precision would be 0 and recall 0, exposing the failure that accuracy hides.

**S5. Two limitations and responsible use. [Intermediate]**
The dataset is small, synthetic and generated with a fixed seed, so its invented relationships may not hold in a real school; and important factors such as health, motivation and family income are missing. The school should treat the output as an early-warning flag for a teacher to review, never as the sole basis for a high-stakes decision such as grading or excluding a learner.

## Practical and problem-solving questions (5)

**P1. 120 rows, 6 exact copies, 19 rows with a missing value, no overlap. How many remain? Show working and pandas. [Basic]**

120 − 6 = 114 rows after removing duplicates. 114 − 19 = **95 rows** remain.

```python
df = df.drop_duplicates()   # removes the 6 copies -> 114 rows
df = df.dropna()            # removes the 19 rows with a missing value -> 95 rows
```

**P2. Fail class: TP=40, FP=10, FN=20, TN=30. Calculate accuracy, precision, recall. [Intermediate]**

- Accuracy = (TP + TN) / total = (40 + 30) / 100 = **0.70**
- Precision = TP / (TP + FP) = 40 / 50 = **0.80** (of those flagged Fail, 80% really failed)
- Recall = TP / (TP + FN) = 40 / 60 = **0.667** (we found 2/3 of the real Fail students)

**P3. Python code: split 20% test, random_state 42, train a decision tree, print accuracy. [Intermediate]**

```python
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(accuracy_score(y_test, predictions))
```

**P4. Columns: student_id, full_name, attendance_rate, previous_term_score, study_hours, family_support, final_result. Which is the target, which are inputs, which are excluded? [Basic]**

Target: `final_result`. Input features: `attendance_rate`, `previous_term_score`, `study_hours`, `family_support` (encoded to numbers). Exclude `student_id` and `full_name`: they are identifiers with no predictive meaning, and a name is personal data that should not be used by a model.

**P5. 1000 students: 900 passed, 100 failed. Model predicts Pass for all. Accuracy, recall for Fail, precision for Pass, explanation, two improvements. [Advanced]**

- Accuracy = 900 / 1000 = **0.90**
- Recall (Fail) = TP / (TP + FN) = 0 / (0 + 100) = **0** — no failing student is found.
- Precision (Pass) = 900 / (900 + 0) = **1.0** — everything flagged Pass really passed.

Explanation: accuracy looks excellent but the model completely fails at the minority class, which is the class we care about. A useful model must be judged with per-class metrics. Improvements: (1) handle the imbalance with class weights or resampling (oversample Fail / undersample Pass); (2) collect more real Fail examples and choose a probability threshold that favours recall, then report precision/recall/F1 and the confusion matrix for both classes.

## Self-assessment table (Section 8.5)

Mark each answer after you finish: **Green** = correct and explainable without notes; **Yellow** = partly correct or only with notes; **Red** = wrong or blank. Reread yellow answers in three days; research red answers and ask the teacher after the vacation.

| Question | Green | Yellow | Red | Correction / topic to revise |
|---|---|---|---|---|
| T1 | ☐ | ☐ | ☐ | |
| T2 | ☐ | ☐ | ☐ | |
| T3 | ☐ | ☐ | ☐ | |
| T4 | ☐ | ☐ | ☐ | |
| T5 | ☐ | ☐ | ☐ | |
| T6 | ☐ | ☐ | ☐ | |
| T7 | ☐ | ☐ | ☐ | |
| T8 | ☐ | ☐ | ☐ | |
| T9 | ☐ | ☐ | ☐ | |
| T10 | ☐ | ☐ | ☐ | |
| S1 | ☐ | ☐ | ☐ | |
| S2 | ☐ | ☐ | ☐ | |
| S3 | ☐ | ☐ | ☐ | |
| S4 | ☐ | ☐ | ☐ | |
| S5 | ☐ | ☐ | ☐ | |
| P1 | ☐ | ☐ | ☐ | |
| P2 | ☐ | ☐ | ☐ | |
| P3 | ☐ | ☐ | ☐ | |
| P4 | ☐ | ☐ | ☐ | |
| P5 | ☐ | ☐ | ☐ | |

Green answers: ____ / 20. Yellow: ____ / 20. Red: ____ / 20. The green share is your estimate of readiness for the ML part of the examination.
