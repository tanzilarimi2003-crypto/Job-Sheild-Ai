from pathlib import Path
import re

from sklearn.metrics.pairwise import cosine_similarity


# Project root
BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    BASE_DIR
    / "ai"
    / "job_matching"
    / "models"
    / "sentence_transformer_model"
)


# Skill database
SKILLS = [
    "python", "java", "c++", "c#", "javascript",
    "typescript", "react", "next.js", "node.js",
    "express", "html", "css", "tailwind",
    "bootstrap", "php", "laravel", "django",
    "flask", "spring boot", "spring", "sql",
    "mysql", "postgresql", "mongodb", "rest api",
    "machine learning", "deep learning",
    "artificial intelligence", "tensorflow",
    "pytorch", "scikit-learn", "pandas", "numpy",
    "matplotlib", "data analysis", "data science",
    "power bi", "excel", "docker", "kubernetes",
    "aws", "azure", "git", "github", "linux",
    "devops", "ci/cd"
]


# Lazy load model only when needed
_model = None


def get_model():
    global _model

    if _model is None:
        from sentence_transformers import SentenceTransformer

        _model = SentenceTransformer(str(MODEL_PATH))

    return _model


def extract_skills(text):

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text.lower()):

            found_skills.append(skill)

    return found_skills


def match_job(resume, job_description):

    if not resume or not resume.strip():
        raise ValueError("Resume cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    # Extract skills
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job_description)

    # Compare skills
    matched_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]

    # Calculate skill coverage
    if job_skills:

        skill_coverage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    else:

        skill_coverage = 0

    # Semantic similarity
    model = get_model()

    resume_embedding = model.encode([resume])
    job_embedding = model.encode([job_description])

    similarity_score = cosine_similarity(
        resume_embedding,
        job_embedding
    )[0][0]

    semantic_score = max(
        0,
        min(100, float(similarity_score) * 100)
    )

    # Combined score
    final_score = (
        semantic_score * 0.70
        +
        skill_coverage * 0.30
    )

    # Recommendation
    if final_score >= 75:
        recommendation = "Strong Match"

    elif final_score >= 50:
        recommendation = "Moderate Match"

    else:
        recommendation = "Weak Match"

    return {
        "semantic_score": round(semantic_score, 2),
        "skill_coverage": round(skill_coverage, 2),
        "final_score": round(final_score, 2),
        "recommendation": recommendation,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "resume_skills_count": len(resume_skills),
        "required_skills_count": len(job_skills)
    }