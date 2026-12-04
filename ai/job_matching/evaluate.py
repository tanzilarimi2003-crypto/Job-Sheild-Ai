import pandas as pd
import os

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ==============================
# PATH CONFIGURATION
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

RESULTS_PATH = os.path.join(
    BASE_DIR,
    "reports",
    "matching_results.csv"
)


# ==============================
# LOAD RESULTS
# ==============================

print("\n===== LOADING MATCHING RESULTS =====")

df = pd.read_csv(RESULTS_PATH)

print(f"Total samples: {len(df)}")


# ==============================
# SET MATCHING THRESHOLD
# ==============================

threshold = 0.50

print(f"\nMatching threshold: {threshold}")


# ==============================
# CREATE PREDICTIONS
# ==============================

df["predicted_label"] = (
    df["similarity_score"] >= threshold
).astype(int)


# ==============================
# ACTUAL LABELS
# ==============================

y_true = df["label"]

y_pred = df["predicted_label"]


# ==============================
# CALCULATE METRICS
# ==============================

accuracy = accuracy_score(
    y_true,
    y_pred
)

precision = precision_score(
    y_true,
    y_pred,
    zero_division=0
)

recall = recall_score(
    y_true,
    y_pred,
    zero_division=0
)

f1 = f1_score(
    y_true,
    y_pred,
    zero_division=0
)


# ==============================
# PRINT RESULTS
# ==============================

print("\n===== MODEL EVALUATION =====")

print(f"Accuracy : {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall   : {recall:.4f}")
print(f"F1 Score : {f1:.4f}")


# ==============================
# CLASSIFICATION REPORT
# ==============================

print("\n===== CLASSIFICATION REPORT =====")

print(
    classification_report(
        y_true,
        y_pred,
        target_names=[
            "Poor Match",
            "Good Match"
        ],
        zero_division=0
    )
)


# ==============================
# CONFUSION MATRIX
# ==============================

print("\n===== CONFUSION MATRIX =====")

cm = confusion_matrix(
    y_true,
    y_pred
)

print(cm)


# ==============================
# SAVE EVALUATION REPORT
# ==============================

report_path = os.path.join(
    BASE_DIR,
    "reports",
    "evaluation_report.txt"
)

with open(
    report_path,
    "w",
    encoding="utf-8"
) as file:

    file.write("Job Matching Evaluation Report\n")
    file.write("===============================\n\n")

    file.write(
        f"Threshold: {threshold}\n\n"
    )

    file.write(
        f"Accuracy : {accuracy:.4f}\n"
    )

    file.write(
        f"Precision: {precision:.4f}\n"
    )

    file.write(
        f"Recall   : {recall:.4f}\n"
    )

    file.write(
        f"F1 Score : {f1:.4f}\n\n"
    )

    file.write(
        "Classification Report\n"
    )

    file.write(
        classification_report(
            y_true,
            y_pred,
            target_names=[
                "Poor Match",
                "Good Match"
            ],
            zero_division=0
        )
    )

    file.write("\nConfusion Matrix\n")
    file.write(str(cm))


# ==============================
# SAVE UPDATED RESULTS
# ==============================

df.to_csv(
    RESULTS_PATH,
    index=False
)


print("\n===== EVALUATION COMPLETE =====")

print(
    f"Evaluation report saved to:\n{report_path}"
)