import pandas as pd
import os


# ==============================
# PATH CONFIGURATION
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "job_matching_dataset.csv"
)


# ==============================
# LOAD DATASET
# ==============================

print("\n===== LOADING DATASET =====")

df = pd.read_csv(DATASET_PATH)

print(f"Dataset shape: {df.shape}")


# ==============================
# CHECK MISSING VALUES
# ==============================

print("\n===== MISSING VALUES =====")

print(df.isnull().sum())


# ==============================
# REMOVE MISSING VALUES
# ==============================

df = df.dropna(
    subset=["resume", "job_description", "label"]
).copy()


# ==============================
# TEXT CLEANING
# ==============================

def clean_text(text):
    text = str(text)
    text = text.lower()
    text = " ".join(text.split())
    return text


df["resume"] = df["resume"].apply(clean_text)
df["job_description"] = df["job_description"].apply(clean_text)


# ==============================
# CHECK LABEL DISTRIBUTION
# ==============================

print("\n===== LABEL DISTRIBUTION =====")

print(df["label"].value_counts())


# ==============================
# DISPLAY SAMPLE DATA
# ==============================

print("\n===== SAMPLE DATA =====")

print(df.head())


# ==============================
# SAVE PROCESSED DATASET
# ==============================

processed_path = os.path.join(
    BASE_DIR,
    "dataset",
    "processed_job_matching_dataset.csv"
)

df.to_csv(
    processed_path,
    index=False
)

print("\n===== PREPROCESSING COMPLETE =====")

print(f"Processed dataset saved to:")
print(processed_path)