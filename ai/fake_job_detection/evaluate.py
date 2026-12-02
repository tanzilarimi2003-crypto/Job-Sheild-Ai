import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# =========================
# 1. Load Dataset
# =========================

df = pd.read_csv("dataset/fake_job_postings.csv")


# =========================
# 2. Select Text Columns
# =========================

text_columns = [
    "title",
    "company_profile",
    "description",
    "requirements",
    "benefits"
]


# =========================
# 3. Handle Missing Values
# =========================

for column in text_columns:
    df[column] = df[column].fillna("")


# =========================
# 4. Combine Text
# =========================

df["job_text"] = (
    df["title"] + " " +
    df["company_profile"] + " " +
    df["description"] + " " +
    df["requirements"] + " " +
    df["benefits"]
)

df["job_text"] = df["job_text"].str.replace(
    r"\s+",
    " ",
    regex=True
).str.strip()


# =========================
# 5. Features and Target
# =========================

X = df["job_text"]
y = df["fraudulent"]


# =========================
# 6. Same Train/Test Split
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# =========================
# 7. Load Saved Models
# =========================

print("\n===== LOADING MODELS =====")

tfidf = joblib.load(
    "models/tfidf_vectorizer.pkl"
)

svm_model = joblib.load(
    "models/svm_model.pkl"
)

print("TF-IDF vectorizer loaded.")
print("Linear SVM model loaded.")


# =========================
# 8. Transform Test Data
# =========================

X_test_tfidf = tfidf.transform(X_test)


# =========================
# 9. Make Predictions
# =========================

print("\n===== MAKING PREDICTIONS =====")

y_pred = svm_model.predict(X_test_tfidf)


# =========================
# 10. Accuracy
# =========================

accuracy = accuracy_score(
    y_test,
    y_pred
)

print("\n===== FINAL ACCURACY =====")
print(f"Accuracy: {accuracy:.4f}")


# =========================
# 11. Classification Report
# =========================

print("\n===== CLASSIFICATION REPORT =====")

report = classification_report(
    y_test,
    y_pred,
    target_names=[
        "Legitimate",
        "Fraudulent"
    ]
)

print(report)


# =========================
# 12. Confusion Matrix
# =========================

cm = confusion_matrix(
    y_test,
    y_pred
)

print("\n===== CONFUSION MATRIX =====")
print(cm)


# =========================
# 13. Save Classification Report
# =========================

with open(
    "reports/classification_report.txt",
    "w"
) as file:

    file.write("Linear SVM - Fake Job Detection\n")
    file.write("=" * 40 + "\n\n")

    file.write(
        f"Accuracy: {accuracy:.4f}\n\n"
    )

    file.write(report)

    file.write("\n\nConfusion Matrix:\n")

    file.write(str(cm))


# =========================
# 14. Plot Confusion Matrix
# =========================

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=[
        "Legitimate",
        "Fraudulent"
    ]
)

disp.plot()

plt.title("Fake Job Detection - Linear SVM")

plt.tight_layout()

plt.savefig(
    "reports/confusion_matrix.png",
    dpi=300
)

plt.show()


# =========================
# 15. Final Result
# =========================

print("\n===== EVALUATION COMPLETE =====")

print(
    "Classification report saved to:"
    " reports/classification_report.txt"
)

print(
    "Confusion matrix saved to:"
    " reports/confusion_matrix.png"
)