import sys
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# CV Analysis AI module directory
CV_ANALYSIS_DIR = BASE_DIR / "ai" / "cv_analysis"


def load_cv_modules():

    if str(CV_ANALYSIS_DIR) not in sys.path:
        sys.path.insert(0, str(CV_ANALYSIS_DIR))

    from cv_reader import read_cv
    from predict import analyze_cv

    return read_cv, analyze_cv


def analyze_cv_file(file_path):
    """
    Read an uploaded CV and analyze its contents.
    """
    read_cv, analyze_cv = load_cv_modules()

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("CV file not found.")

    cv_text = read_cv(str(path))

    if not cv_text or not cv_text.strip():
        raise ValueError("Could not extract text from the CV.")

    result = analyze_cv(cv_text)

    skills = result["skills"]
    education = result["education"]
    experience = result["experience"]

    suggestions = []

    if len(skills) < 10:
        suggestions.append("Add more relevant technical skills.")

    if "project management" not in skills:
        suggestions.append(
            "Consider adding project management skills if relevant."
        )

    if "github" not in skills:
        suggestions.append(
            "Include your GitHub profile and relevant repositories."
        )

    if "docker" not in skills:
        suggestions.append(
            "Consider learning Docker and containerization."
        )

    if "machine learning" not in skills:
        suggestions.append(
            "Consider adding AI/ML skills if relevant."
        )

    completeness_keywords = {
        "Education": ["education", "bachelor", "bsc", "university"],
        "Experience": ["experience", "worked", "intern"],
        "Projects": ["projects", "project"],
        "Technical Skills": ["technical skills", "skills"]
    }

    completeness = {}

    for section, keywords in completeness_keywords.items():
        completeness[section] = (
            "Found"
            if any(keyword in cv_text.lower() for keyword in keywords)
            else "Not Found"
        )

    return {
        "skills": skills,
        "education": education,
        "experience": experience,
        "total_skills": len(skills),
        "suggestions": suggestions,
        "completeness": completeness
    }