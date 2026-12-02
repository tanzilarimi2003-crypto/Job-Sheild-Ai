import pandas as pd
from sklearn.model_selection import train_test_split


# =========================
# 1. Load Dataset
# =========================

df = pd.read_csv("dataset/fake_job_postings.csv")


# =========================
# 2. Select Important Columns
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
# 4. Combine Text Columns
# =========================

df["job_text"] = (
    df["title"] + " " +
    df["company_profile"] + " " +
    df["description"] + " " +
    df["requirements"] + " " +
    df["benefits"]
)


# =========================
# 5. Remove Extra Spaces
# =========================

df["job_text"] = df["job_text"].str.replace(
    r"\s+",
    " ",
    regex=True
).str.strip()


# =========================
# 6. Remove Empty Text
# =========================

df = df[df["job_text"].str.len() > 0]


# =========================
# 7. Features and Target
# =========================

X = df["job_text"]
y = df["fraudulent"]


# =========================
# 8. Train/Test Split
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# =========================
# 9. Display Results
# =========================

print("\n===== PREPROCESSING RESULTS =====")

print("Total samples:", len(df))

print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nTraining class distribution:")
print(y_train.value_counts())

print("\nTesting class distribution:")
print(y_test.value_counts())

print("\nExample processed job text:")
print(X_train.iloc[0])