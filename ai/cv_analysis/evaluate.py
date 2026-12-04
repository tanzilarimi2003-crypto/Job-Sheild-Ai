import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

# Load dataset
df = pd.read_csv("dataset/processed_cv_analysis_dataset.csv")

df["expected_skills"] = df["expected_skills"].apply(
    lambda x: x.split(";")
)

X = df["cv_text"]
y = df["expected_skills"]

# Load saved models
tfidf = joblib.load("models/tfidf_vectorizer.pkl")
model = joblib.load("models/cv_skill_model.pkl")
mlb = joblib.load("models/skill_encoder.pkl")

# Encode labels
y_encoded = mlb.transform(y)

# Transform CV text
X_tfidf = tfidf.transform(X)

# Predictions
predictions = model.predict(X_tfidf)

# Evaluation
print("\n===== CV ANALYSIS MODEL EVALUATION =====")

print("Accuracy:", accuracy_score(y_encoded, predictions))
print(
    "Precision:",
    precision_score(y_encoded, predictions, average="micro", zero_division=0)
)
print(
    "Recall:",
    recall_score(y_encoded, predictions, average="micro", zero_division=0)
)
print(
    "F1 Score:",
    f1_score(y_encoded, predictions, average="micro", zero_division=0)
)

report = classification_report(
    y_encoded,
    predictions,
    target_names=mlb.classes_,
    zero_division=0
)

print("\n===== CLASSIFICATION REPORT =====")
print(report)

# Save report
with open(
    "reports/evaluation_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("CV ANALYSIS MODEL EVALUATION\n\n")
    file.write(report)

print("\nEvaluation report saved.")