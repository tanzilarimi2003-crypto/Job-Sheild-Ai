
from pathlib import Path

import joblib


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_DIR = (
    BASE_DIR
    / "ai"
    / "fake_job_detection"
    / "models"
)

# Lazy load models only when needed
vectorizer = None
model = None


def load_models():
    global vectorizer, model

    if vectorizer is None or model is None:
        vectorizer = joblib.load(
            MODEL_DIR / "tfidf_vectorizer.pkl"
        )

        model = joblib.load(
            MODEL_DIR / "best_model.pkl"
        )


def predict_fake_job(job_text: str):

    # Validate input
    if not job_text or not job_text.strip():
        raise ValueError("Job posting cannot be empty.")

    # Load models when prediction is requested
    load_models()

    # Same preprocessing as original predict.py
    job_text = " ".join(job_text.split())

    # TF-IDF transformation
    job_tfidf = vectorizer.transform([job_text])

    # Model prediction
    prediction = int(model.predict(job_tfidf)[0])

    # SVM decision score
    decision_score = float(
        model.decision_function(job_tfidf)[0]
    )

    # Generate result
    if prediction == 1:
        result = {
            "prediction": "FRAUDULENT",
            "decision_score": decision_score,
            "is_fraudulent": True,
            "message": "Warning: This job posting may be fake."
        }
    else:
        result = {
            "prediction": "LEGITIMATE",
            "decision_score": decision_score,
            "is_fraudulent": False,
            "message": "This job posting appears legitimate."
        }

    return result
