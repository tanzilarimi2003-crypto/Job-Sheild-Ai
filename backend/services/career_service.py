
import json
import re

from pathlib import Path


# Project root
BASE_DIR = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    BASE_DIR
    / "ai"
    / "career_recommendation"
    / "models"
    / "career_knowledge_base.json"
)


# Load career knowledge base
with open(MODEL_PATH, "r", encoding="utf-8") as file:
    careers = json.load(file)


def clean_skills(text):

    return {
        skill.strip().lower()
        for skill in re.split(r"[,;\n]", text)
        if skill.strip()
    }


def recommend_careers(user_skills):

    if not user_skills:
        raise ValueError("Please provide at least one skill.")

    results = []

    for career in careers:

        required_skills = set(career["required_skills"])

        matched_skills = user_skills.intersection(
            required_skills
        )

        missing_skills = required_skills - user_skills

        if not required_skills:
            continue

        score = (
            len(matched_skills) / len(required_skills)
        ) * 100

        results.append({

            "career_path": career["career_path"],

            "score": round(score, 2),

            "matched_skills": sorted(matched_skills),

            "missing_skills": sorted(missing_skills),

            "recommended_tools": career["recommended_tools"],

            "description": career["description"]

        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:5]


def get_career_recommendations(skills_text):

    user_skills = clean_skills(skills_text)

    recommendations = recommend_careers(user_skills)

    return {
        "detected_skills": sorted(user_skills),
        "total_skills": len(user_skills),
        "recommendations": recommendations
    }
