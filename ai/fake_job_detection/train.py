import os
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    precision_score,
    recall_score,
    f1_score,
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
    "benefits",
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
    df["title"] + " "
    + df["company_profile"] + " "
    + df["description"] + " "
    + df["requirements"] + " "
    + df["benefits"]
)

df["job_text"] = df["job_text"].str.replace(
    r"\s+",
    " ",
    regex=True,
).str.strip()


# =========================
# 5. Features and Target
# =========================

X = df["job_text"]
y = df["fraudulent"]


# =========================
# 6. Train/Test Split
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)


# =========================
# 7. TF-IDF
# =========================

print("\n===== TF-IDF VECTORIZATION =====")

tfidf = TfidfVectorizer(
    max_features=50000,
    ngram_range=(1, 2),
    min_df=2,
    sublinear_tf=True,
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("Training matrix shape:", X_train_tfidf.shape)
print("Testing matrix shape:", X_test_tfidf.shape)


# =========================
# 8. Logistic Regression
# =========================

print("\n===== LOGISTIC REGRESSION =====")

logistic_model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    random_state=42,
)

logistic_model.fit(X_train_tfidf, y_train)

logistic_pred = logistic_model.predict(X_test_tfidf)

logistic_accuracy = accuracy_score(
    y_test,
    logistic_pred,
)

print("\nAccuracy:", logistic_accuracy)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        logistic_pred,
        target_names=["Legitimate", "Fraudulent"],
    )
)


# =========================
# 9. Linear SVM
# =========================

print("\n===== LINEAR SVM =====")

svm_model = LinearSVC(
    class_weight="balanced",
    random_state=42,
)

svm_model.fit(X_train_tfidf, y_train)

svm_pred = svm_model.predict(X_test_tfidf)

svm_accuracy = accuracy_score(
    y_test,
    svm_pred,
)

print("\nAccuracy:", svm_accuracy)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        svm_pred,
        target_names=["Legitimate", "Fraudulent"],
    )
)


# =========================
# 10. Save Models
# =========================

os.makedirs("models", exist_ok=True)

joblib.dump(
    logistic_model,
    "models/logistic_regression.pkl",
)

joblib.dump(
    svm_model,
    "models/svm_model.pkl",
)

joblib.dump(
    tfidf,
    "models/tfidf_vectorizer.pkl",
)


# =========================
# 11. Compare Models
# =========================

print("\n===== MODEL COMPARISON =====")

print(
    f"Logistic Regression Accuracy: {logistic_accuracy:.4f}"
)

print(
    f"Linear SVM Accuracy: {svm_accuracy:.4f}"
)

# Model comparison
comparison = pd.DataFrame({
    "Model": ["Logistic Regression", "Linear SVM"],
    "Accuracy": [
        accuracy_score(y_test, logistic_pred),
        accuracy_score(y_test, svm_pred),
    ],
    "Precision": [
        precision_score(y_test, logistic_pred),
        precision_score(y_test, svm_pred),
    ],
    "Recall": [
        recall_score(y_test, logistic_pred),
        recall_score(y_test, svm_pred),
    ],
    "F1 Score": [
        f1_score(y_test, logistic_pred),
        f1_score(y_test, svm_pred),
    ],
})

os.makedirs("reports", exist_ok=True)

comparison.to_csv(
    "reports/model_comparison.csv",
    index=False,
)

# Save best model
joblib.dump(
    svm_model,
    "models/best_model.pkl",
)

# Training results chart
ax = comparison.set_index("Model")[
    ["Accuracy", "Precision", "Recall", "F1 Score"]
].plot(kind="bar", figsize=(10, 6))

for container in ax.containers:
    ax.bar_label(container, fmt="%.3f", padding=3, fontsize=8)

plt.title("Fake Job Detection Model Comparison")
plt.ylabel("Score")
plt.ylim(0, 1.12)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "reports/training_results.png",
    dpi=300,
)

plt.close()

print("Model comparison saved.")
print("Best model saved.")
print("Training results chart saved.")
print("\nModels saved successfully.")