import pandas as pd
import os

# Dataset path
DATASET_PATH = "dataset/career_skills_dataset.csv"

# Load dataset
df = pd.read_csv(DATASET_PATH)

print("\n===== ORIGINAL DATASET =====")
print(df.head())

# Check dataset information
print("\n===== DATASET INFORMATION =====")
print("Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# Remove rows with missing career paths
df = df.dropna(subset=["career_path"])

# Fill missing values
df = df.fillna("")

# Clean required skills
df["required_skills"] = df["required_skills"].apply(
    lambda skills: ";".join(
        skill.strip().lower()
        for skill in skills.split(";")
        if skill.strip()
    )
)

# Remove duplicate career paths
df = df.drop_duplicates(subset=["career_path"])

# Save processed dataset
os.makedirs("dataset", exist_ok=True)

OUTPUT_PATH = "dataset/processed_career_skills_dataset.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\n===== PREPROCESSING COMPLETE =====")
print("Processed Dataset Shape:", df.shape)
print("Total Career Paths:", df["career_path"].nunique())
print("Saved:", OUTPUT_PATH)

print("\n===== AVAILABLE CAREER PATHS =====")
for career in df["career_path"]:
    print("-", career)