
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/fake_job_postings.csv")

# 1. Dataset shape
print("\n===== DATASET SHAPE =====")
print(df.shape)

# 2. First five rows
print("\n===== FIRST FIVE ROWS =====")
print(df.head())

# 3. Column names
print("\n===== COLUMNS =====")
print(df.columns.tolist())

# 4. Dataset information
print("\n===== DATASET INFO =====")
df.info()

# 5. Missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# 6. Duplicate rows
print("\n===== DUPLICATES =====")
print(df.duplicated().sum())

# 7. Target distribution
print("\n===== FRAUDULENT DISTRIBUTION =====")
print(df["fraudulent"].value_counts())

# 8. Target percentage
print("\n===== FRAUDULENT PERCENTAGE =====")
print(df["fraudulent"].value_counts(normalize=True) * 100)
