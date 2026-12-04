import pandas as pd
import os
import re

# Dataset path
DATASET_PATH = "dataset/cv_analysis_dataset.csv"

# Load dataset
df = pd.read_csv(DATASET_PATH)

print("\n===== ORIGINAL DATASET =====")
print(df.head())

# Dataset information
print("\n===== DATASET INFORMATION =====")
print("Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Remove rows without CV text
df = df.dropna(subset=["cv_text"])

# Fill missing values
df = df.fillna("")

# Clean CV text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["cv_text"] = df["cv_text"].apply(clean_text)

# Clean expected skills
def clean_skills(skills):
    return ";".join(
        skill.strip().lower()
        for skill in str(skills).split(";")
        if skill.strip()
    )

df["expected_skills"] = df["expected_skills"].apply(clean_skills)

# Remove duplicate CV records
df = df.drop_duplicates(subset=["cv_text"])

# Save processed dataset
os.makedirs("dataset", exist_ok=True)

OUTPUT_PATH = "dataset/processed_cv_analysis_dataset.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\n===== PREPROCESSING COMPLETE =====")
print("Processed Dataset Shape:", df.shape)

print("Total CV Records:", len(df))

print("Saved:", OUTPUT_PATH)