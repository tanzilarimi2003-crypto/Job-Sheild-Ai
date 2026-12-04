import pandas as pd
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multiclass import OneVsRestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.model_selection import train_test_split

# Load processed dataset
df = pd.read_csv("dataset/processed_cv_analysis_dataset.csv")

# Convert skills into lists
df["expected_skills"] = df["expected_skills"].apply(
    lambda x: x.split(";")
)

# Prepare text and labels
X = df["cv_text"]
y = df["expected_skills"]

# Convert multiple skills into binary labels
mlb = MultiLabelBinarizer()
y_encoded = mlb.fit_transform(y)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42
)

# TF-IDF
tfidf = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1, 2),
    stop_words="english"
)

X_train_tfidf = tfidf.fit_transform(X_train)

# Train multi-label classification model
model = OneVsRestClassifier(
    LogisticRegression(max_iter=1000)
)

model.fit(X_train_tfidf, y_train)

# Save models
os.makedirs("models", exist_ok=True)

joblib.dump(tfidf, "models/tfidf_vectorizer.pkl")
joblib.dump(model, "models/cv_skill_model.pkl")
joblib.dump(mlb, "models/skill_encoder.pkl")

print("\n===== CV ANALYSIS MODEL TRAINING =====")

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))

print("Total Skill Categories:", len(mlb.classes_))

print("\nAvailable Skills:")

for skill in mlb.classes_:
    print("-", skill)

print("\nModels saved successfully.")