# Machine Learning — live defence sheet (Section 10.3)

Study material for the presentation. Practise answering these aloud without reading your notes, then demonstrate the notebook from the repository.

## What to show in 2–3 minutes

1. Open `notebooks/student_performance_executed.ipynb` (or the clean notebook and run it live).
2. Show the data inspection cell: 163 rows, 3 duplicates, 5 missing attendance values.
3. Show one chart and say what it proves (e.g. Pass students average 71.4 vs 52.1 for Fail).
4. Show the confusion matrix `[[9,4],[4,15]]` and read the four cells out loud.
5. State accuracy 0.750, precision and recall for Fail 0.692, and one honest limitation.

## Questions you must answer without notes

**Why a Decision Tree?** It asks simple yes/no questions that I can draw and explain; with only 160 rows a shallow tree is enough. I limited `max_depth=4` to stop it memorising noise (overfitting). I could have used KNN or Logistic Regression.

**Why remove duplicates?** Three rows were exact copies. Leaving them would make those students count more than once and bias training and testing. I used `drop_duplicates()` before splitting.

**Why fill missing attendance with the median rather than delete the rows?** The other columns of those students were still useful. The median (70.8) is not pulled by extreme values the way the mean can be.

**What is precision and what is recall here?** Precision(Fail) = 9/(9+4) = 0.692: of the students flagged Fail, 69% really failed. Recall(Fail) = 9/(9+4) = 0.692: we found 69% of the real Fail students. Both are the same number only because the two error counts happen to both be 4.

**Which class is predicted better and why?** Pass: 15 correct vs 9 for Fail; Pass precision and recall are 15/(15+4) = 0.789. The Fail class is smaller and harder to separate.

**Why not report accuracy alone?** 101 of 160 students pass, so a model that always predicts Pass would look good on a balanced test set and still find no at-risk learner. Precision, recall and the matrix reveal that.

**What would you improve with more time?** More real data, more features (health, motivation), cross-validation, comparison with other algorithms and threshold tuning to raise recall for Fail.

**What does each line of the model code do?** `train_test_split` holds back 20% with a fixed seed; `DecisionTreeClassifier(max_depth=4, random_state=42)` creates the model; `.fit` learns from training rows; `.predict` produces labels for the test set; the metric functions compare predictions with the real labels.

## Small live changes you should be able to make

- Change `test_size=0.2` to `0.25` and rerun — say how the train/test row counts change.
- Change `max_depth=4` to `2` and rerun — say whether accuracy drops and why a shallower tree underfits.
- Swap precision for the Pass class by using `pos_label=1` and explain the new value (0.789).
- Add a print of `clean["final_result"].value_counts()` and read the class balance aloud.
