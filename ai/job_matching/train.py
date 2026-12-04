import pandas as pd
import numpy as np
import os
import joblib

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# ==============================
# PATH CONFIGURATION
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "processed_job_matching_dataset.csv"
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

REPORT_DIR = os.path.join(
    BASE_DIR,
    "reports"
)

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)


# ==============================
# LOAD DATASET
# ==============================

print("\n===== LOADING DATASET =====")

df = pd.read_csv(DATASET_PATH)

print(f"Dataset shape: {df.shape}")


# ==============================
# LOAD SENTENCE TRANSFORMER
# ==============================

print("\n===== LOADING SENTENCE TRANSFORMER =====")

model_name = "all-MiniLM-L6-v2"

model = SentenceTransformer(model_name)

print(f"Model loaded: {model_name}")


# ==============================
# CREATE EMBEDDINGS
# ==============================

print("\n===== CREATING RESUME EMBEDDINGS =====")

resume_embeddings = model.encode(
    df["resume"].tolist(),
    show_progress_bar=True
)

print("\n===== CREATING JOB DESCRIPTION EMBEDDINGS =====")

job_embeddings = model.encode(
    df["job_description"].tolist(),
    show_progress_bar=True
)


# ==============================
# CALCULATE COSINE SIMILARITY
# ==============================

print("\n===== CALCULATING SIMILARITY =====")

similarity_scores = []

for resume_embedding, job_embedding in zip(
    resume_embeddings,
    job_embeddings
):
    score = cosine_similarity(
        [resume_embedding],
        [job_embedding]
    )[0][0]

    similarity_scores.append(score)


df["similarity_score"] = similarity_scores


# ==============================
# CONVERT SCORE TO PERCENTAGE
# ==============================

df["matching_percentage"] = (
    df["similarity_score"] * 100
).round(2)


# ==============================
# DISPLAY RESULTS
# ==============================

print("\n===== MATCHING RESULTS =====")

print(
    df[
        [
            "resume",
            "job_description",
            "label",
            "similarity_score",
            "matching_percentage"
        ]
    ]
)


# ==============================
# SAVE EMBEDDING MODEL
# ==============================

model_path = os.path.join(
    MODEL_DIR,
    "sentence_transformer_model"
)

model.save(model_path)

print("\n===== MODEL SAVED =====")

print(f"Model saved to:")
print(model_path)


# ==============================
# SAVE RESULTS
# ==============================

results_path = os.path.join(
    REPORT_DIR,
    "matching_results.csv"
)

df.to_csv(
    results_path,
    index=False
)

print("\n===== RESULTS SAVED =====")

print(f"Results saved to:")
print(results_path)


# ==============================
# SAVE EMBEDDINGS
# ==============================

embeddings_path = os.path.join(
    MODEL_DIR,
    "resume_embeddings.npy"
)

job_embeddings_path = os.path.join(
    MODEL_DIR,
    "job_embeddings.npy"
)

np.save(
    embeddings_path,
    resume_embeddings
)

np.save(
    job_embeddings_path,
    job_embeddings
)

print("\n===== EMBEDDINGS SAVED =====")

print("\n===== TRAINING COMPLETE =====")