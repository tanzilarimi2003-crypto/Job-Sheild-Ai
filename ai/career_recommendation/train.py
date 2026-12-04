import pandas as pd
import json
import os

# Load processed dataset
DATASET_PATH = "dataset/processed_career_skills_dataset.csv"

df = pd.read_csv(DATASET_PATH)

# Create career knowledge base
career_knowledge_base = []

for _, row in df.iterrows():

    career = {
        "career_path": row["career_path"],
        "required_skills": row["required_skills"].split(";"),
        "description": row["description"],
        "recommended_tools": row["recommended_tools"].split(";")
    }

    career_knowledge_base.append(career)

# Create models directory
os.makedirs("models", exist_ok=True)

# Save knowledge base
OUTPUT_PATH = "models/career_knowledge_base.json"

with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
    json.dump(
        career_knowledge_base,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\n===== CAREER KNOWLEDGE BASE CREATED =====")

print("Total Career Paths:", len(career_knowledge_base))

print("\nAvailable Careers:")

for career in career_knowledge_base:
    print("-", career["career_path"])

print("\nSaved:", OUTPUT_PATH)