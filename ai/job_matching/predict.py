
import os
import re

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


# ==============================
# PATH CONFIGURATION
# ==============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "sentence_transformer_model"
)


# ==============================
# SKILL DATABASE
# ==============================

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


# ==============================
# LOAD MODEL
# ==============================

print("\n===== LOADING MODEL =====")

model = SentenceTransformer(MODEL_PATH)

print("Model loaded successfully.")


# ==============================
# USER INPUT
# ==============================

print("\n===== JOB MATCHING SYSTEM =====")

print("\nEnter candidate CV / skills:")
resume = input("> ")

print("\nEnter Job Description:")
job_description = input("> ")


# ==============================
# TEXT NORMALIZATION
# ==============================

resume_lower = resume.lower()
job_lower = job_description.lower()


# ==============================
# SKILL EXTRACTION
# ==============================

def extract_skills(text):

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):

            found_skills.append(skill)

    return found_skills


resume_skills = extract_skills(resume_lower)
job_skills = extract_skills(job_lower)


# ==============================
# SKILL COMPARISON
# ==============================

matched_skills = [
    skill for skill in job_skills
    if skill in resume_skills
]

missing_skills = [
    skill for skill in job_skills
    if skill not in resume_skills
]


# ==============================
# SKILL COVERAGE
# ==============================

if job_skills:

    skill_coverage = (
        len(matched_skills) / len(job_skills)
    ) * 100

else:

    skill_coverage = 0


# ==============================
# SEMANTIC SIMILARITY
# ==============================

resume_embedding = model.encode([resume])
job_embedding = model.encode([job_description])

similarity_score = cosine_similarity(
    resume_embedding,
    job_embedding
)[0][0]

semantic_score = max(
    0,
    min(100, similarity_score * 100)
)


# ==============================
# COMBINED MATCH SCORE
# ==============================

SEMANTIC_WEIGHT = 0.70
SKILL_WEIGHT = 0.30

final_score = (
    semantic_score * SEMANTIC_WEIGHT
    +
    skill_coverage * SKILL_WEIGHT
)


# ==============================
# RECOMMENDATION
# ==============================

if final_score >= 75:

    recommendation = "Strong Match"

elif final_score >= 50:

    recommendation = "Moderate Match"

else:

    recommendation = "Weak Match"


# ==============================
# DISPLAY RESULTS
# ==============================

print("\n================================")
print("       JOB MATCHING RESULT")
print("================================")

print(f"Semantic Similarity: {semantic_score:.2f}%")
print(f"Skill Coverage:      {skill_coverage:.2f}%")

print("--------------------------------")

print(f"Final Match Score:   {final_score:.2f}%")
print(f"Recommendation:      {recommendation}")


# ==============================
# MATCHED SKILLS
# ==============================

print("\n===== MATCHED SKILLS =====")

if matched_skills:

    for skill in matched_skills:
        print(f"- {skill}")

else:

    print("No matching skills found.")


# ==============================
# MISSING SKILLS
# ==============================

print("\n===== MISSING SKILLS =====")

if missing_skills:

    for skill in missing_skills:
        print(f"- {skill}")

else:

    print("No missing skills detected from the current skill database.")


# ==============================
# SKILL SUMMARY
# ==============================

print("\n===== SKILL SUMMARY =====")

print(f"Resume skills detected: {len(resume_skills)}")
print(f"Required skills detected: {len(job_skills)}")
print(f"Matched skills: {len(matched_skills)}")
print(f"Missing skills: {len(missing_skills)}")


# ==============================
# FINAL INTERPRETATION
# ==============================

print("\n===== INTERPRETATION =====")

if recommendation == "Strong Match":

    print("The candidate has a strong overall match with this job.")

elif recommendation == "Moderate Match":

    print("The candidate has a moderate overall match. Some improvements may be needed.")

else:

    print("The candidate has a low overall match. More relevant skills may be required.")


print("\n================================")
