# ML results (from the reference run)

- Raw rows: 163; after cleaning: 160
- Duplicates removed: 3
- Missing attendance values filled: 5
- Training rows: 128; testing rows: 32
- Accuracy: 0.750
- Confusion matrix: [[9, 4], [4, 15]]
- Precision (Fail): 0.692
- Recall (Fail): 0.692

Basic statistics:

       previous_score  study_hours  attendance_rate
count          160.00       160.00           160.00
mean            64.28        10.69            71.30
std             18.28         5.56            14.13
min             35.00         1.10            45.10
25%             48.00         5.88            58.50
50%             64.50        10.65            70.80
75%             78.00        15.62            83.22
max             98.00        20.00           100.00

Screenshots (real Google Colab captures of the executed notebook, saved as PNG):
- `01_data_cleaning.png` — inspection output: shape, column types, missing values, duplicated rows, describe().
- `02_analysis_charts.png` — the three charts produced by the notebook.
- `03_model_training.png` — features, target, 128 training rows / 32 testing rows, 80/20 split.
- `04_evaluation.png` — accuracy 0.750, confusion matrix [[9,4],[4,15]], precision/recall 0.692.

Rewrite these results in your own report and explain every number.
