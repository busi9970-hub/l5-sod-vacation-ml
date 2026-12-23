"""Study-reference runner for the ML project.

Produces: cleaning summary, three charts, training summary, evaluation metrics,
four screenshot PNGs and report/RESULTS.md.

Run from this folder:  /tmp/opencode/l5venv/bin/python run_pipeline.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
)

BASE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SHOTS, exist_ok=True)


def text_image(filename, title, lines):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.axis("off")
    ax.set_title(title, fontsize=16, fontweight="bold")
    ax.text(0.02, 0.94, "\n".join(lines), va="top", fontsize=11, family="monospace")
    fig.tight_layout()
    fig.savefig(os.path.join(SHOTS, filename), dpi=110)
    plt.close(fig)


# 1. Load and inspect
df = pd.read_csv(os.path.join(BASE, "data", "students.csv"))
raw_shape = df.shape
missing = df.isnull().sum()
duplicates = int(df.duplicated().sum())
raw_head = df.head().to_string(index=False)

text_image(
    "01_data_cleaning.png",
    "1. Data inspection and cleaning",
    [
        f"Raw shape: {raw_shape[0]} rows x {raw_shape[1]} columns",
        "",
        "Missing values per column:",
        missing.to_string(),
        "",
        f"Duplicated rows found: {duplicates}",
        "",
        "First rows before cleaning:",
        raw_head,
        "",
        "Cleaning decisions:",
        "- drop duplicated rows",
        "- fill missing attendance_rate with the median",
        "- keep previous_score and attendance_rate inside 0..100",
        "- encode family_support: low=0, medium=1, high=2",
        "- exclude student_ref (identifier, not a feature)",
    ],
)

clean = df.drop_duplicates().copy()
clean["attendance_rate"] = clean["attendance_rate"].fillna(
    clean["attendance_rate"].median()
)
clean = clean[
    clean["previous_score"].between(0, 100)
    & clean["attendance_rate"].between(0, 100)
]
support_map = {"low": 0, "medium": 1, "high": 2}
clean["support_code"] = clean["family_support"].map(support_map)
clean_shape = clean.shape

# 2. Statistics and three explained charts
stats = clean[["previous_score", "study_hours", "attendance_rate"]].describe().round(2)
fig, axes = plt.subplots(1, 3, figsize=(16, 4))
clean["final_result"].value_counts().plot(
    kind="bar", ax=axes[0], title="Pass / Fail counts", color=["green", "red"]
)
clean["attendance_rate"].plot(
    kind="hist", bins=12, ax=axes[1], title="Attendance distribution"
)
clean.groupby("final_result")["previous_score"].mean().plot(
    kind="bar", ax=axes[2], title="Mean previous score by result"
)
for ax in axes:
    ax.tick_params(labelsize=8)
fig.suptitle("2. Analysis and visualizations")
fig.tight_layout()
fig.savefig(os.path.join(SHOTS, "02_analysis_charts.png"), dpi=110)
plt.close(fig)

# 3. Model training
X = clean[["previous_score", "study_hours", "attendance_rate", "support_code"]]
y = clean["final_result"].map({"Pass": 1, "Fail": 0})
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

text_image(
    "03_model_training.png",
    "3. Model development",
    [
        f"Rows after cleaning: {clean_shape[0]}",
        "Features (X): previous_score, study_hours, attendance_rate, support_code",
        "Target (y): final_result (Pass=1, Fail=0)",
        "",
        f"Training rows: {len(X_train)}",
        f"Testing rows:  {len(X_test)}",
        "Split: 80/20, random_state=42",
        "Algorithm: Decision Tree, max_depth=4",
        "Model fitted with .fit(X_train, y_train)",
        "Predictions made with .predict(X_test)",
        "",
        "Why this algorithm: a short tree can be drawn and explained;",
        "it asks yes/no questions about attendance and previous score.",
    ],
)

# 4. Evaluation (Fail is class 0)
accuracy = accuracy_score(y_test, predictions)
cm = confusion_matrix(y_test, predictions)
precision = precision_score(y_test, predictions, pos_label=0)
recall = recall_score(y_test, predictions, pos_label=0)
class_report_lines = [
    f"Accuracy on testing set: {accuracy:.3f}",
    "",
    "Confusion matrix (rows = actual, columns = predicted):",
    "               Pred Fail   Pred Pass",
    f"Actual Fail        {cm[0][0]:>3}         {cm[0][1]:>3}",
    f"Actual Pass        {cm[1][0]:>3}         {cm[1][1]:>3}",
    "",
    f"Precision for Fail: {precision:.3f}",
    f"Recall for Fail:    {recall:.3f}",
    "",
    "Best predicted class: read from the diagonal above.",
    "",
    "Limitations: small synthetic dataset, invented relationships,",
    "no motivation/health factors. Do not rely on it alone.",
]
text_image("04_evaluation.png", "4. Model evaluation", class_report_lines)

with open(os.path.join(BASE, "report", "RESULTS.md"), "w") as f:
    f.write("# ML results (from the reference run)\n\n")
    f.write(f"- Raw rows: {raw_shape[0]}; after cleaning: {clean_shape[0]}\n")
    f.write(f"- Duplicates removed: {duplicates}\n")
    f.write(f"- Missing attendance values filled: {int(missing['attendance_rate'])}\n")
    f.write(f"- Training rows: {len(X_train)}; testing rows: {len(X_test)}\n")
    f.write(f"- Accuracy: {accuracy:.3f}\n")
    f.write(f"- Confusion matrix: [[{cm[0][0]}, {cm[0][1]}], [{cm[1][0]}, {cm[1][1]}]]\n")
    f.write(f"- Precision (Fail): {precision:.3f}\n")
    f.write(f"- Recall (Fail): {recall:.3f}\n\n")
    f.write("Basic statistics:\n\n")
    f.write(stats.to_string())
    f.write("\n\nScreenshots: 01_data_cleaning.png, 02_analysis_charts.png, "
            "03_model_training.png, 04_evaluation.png\n")
    f.write("\nRewrite these results in your own report and explain every number.\n")

print(f"Done. Accuracy={accuracy:.3f}, precision(Fail)={precision:.3f}, "
      f"recall(Fail)={recall:.3f}, rows={clean_shape[0]}")
