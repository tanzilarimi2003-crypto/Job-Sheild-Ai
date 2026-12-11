
from cv_reader import read_cv
import re


SKILLS = [
    "python", "java", "javascript", "typescript", "c++", "c#",
    "react", "next.js", "node.js", "express",
    "html", "css", "tailwind", "bootstrap",
    "sql", "mysql", "postgresql", "mongodb",
    "rest api", "spring boot",
    "machine learning", "deep learning",
    "scikit-learn", "tensorflow", "pytorch",
    "pandas", "numpy", "matplotlib",
    "data analysis", "data science",
    "power bi", "excel",
    "docker", "kubernetes", "aws", "azure",
    "git", "github", "linux", "ci/cd",
    "figma", "wireframing", "prototyping",
    "user research", "ui design", "ux design",
    "selenium", "manual testing",
    "automation testing", "postman",
    "networking", "ethical hacking",
    "wireshark", "security",
    "agile", "scrum", "project management",
    "market research", "product strategy",
    "c", "flask", "redis", "rabbitmq", "kafka",
    "llm", "llms", "prompt engineering",
    "ai", "artificial intelligence",
    "product roadmap", "feature prioritization",
    "user stories", "product documentation",
    "business requirements analysis",
    "stakeholder communication",
    "ai-assisted development"
]


def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found.append(skill)

    return sorted(set(found))


def extract_education(text):
    keywords = [
        "bsc", "bachelor", "msc", "master",
        "phd", "diploma", "computer science",
        "engineering"
    ]

    return [
        item for item in keywords
        if item in text.lower()
    ]


def extract_experience(text):
    keywords = [
        "intern", "instructor", "developer",
        "analyst", "engineer", "manager",
        "experience", "worked"
    ]

    return [
        item for item in keywords
        if item in text.lower()
    ]


def analyze_cv(text):
    return {
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text)
    }


# Run CLI only when this file is executed directly
if __name__ == "__main__":

    print("\n===== JOBSHIELD AI CV ANALYSIS =====")

    file_path = input("\nEnter PDF/DOCX CV path: ").strip().strip('"')

    cv_text = read_cv(file_path)

    if not cv_text.strip():
        print("\nUnable to read CV.")

    else:
        result = analyze_cv(cv_text)

        print("\n===== CV ANALYSIS REPORT =====")

        print("\nDETECTED SKILLS:")
        for skill in result["skills"]:
            print("-", skill)

        print("\nEDUCATION INDICATORS:")
        for item in result["education"]:
            print("-", item)

        print("\nEXPERIENCE INDICATORS:")
        for item in result["experience"]:
            print("-", item)

        print("\nTOTAL SKILLS:", len(result["skills"]))

        print("\n===== ANALYSIS COMPLETE =====")

        print("\n===== CV IMPROVEMENT SUGGESTIONS =====")

        suggestions = []

        if len(result["skills"]) < 10:
            suggestions.append(
                "Add more relevant technical skills to your CV."
            )

        if "project management" not in result["skills"]:
            suggestions.append(
                "Consider adding project management skills if relevant."
            )

        if "github" not in result["skills"]:
            suggestions.append(
                "Include your GitHub profile and relevant repositories."
            )

        if "docker" not in result["skills"]:
            suggestions.append(
                "Consider learning Docker and containerization."
            )

        if "machine learning" not in result["skills"]:
            suggestions.append(
                "Consider adding AI or Machine Learning skills if relevant."
            )

        if suggestions:
            for index, suggestion in enumerate(suggestions, start=1):
                print(f"{index}. {suggestion}")
        else:
            print("Your CV covers the current basic skill checks.")

        print("\n===== CV COMPLETENESS CHECK =====")

        sections = {
            "Education": ["education", "bachelor", "bsc", "university"],
            "Experience": ["experience", "worked", "intern"],
            "Projects": ["projects", "project"],
            "Technical Skills": ["technical skills", "skills"]
        }

        for section, keywords in sections.items():
            found = any(
                keyword in cv_text.lower()
                for keyword in keywords
            )

            status = "Found" if found else "Not Found"
            print(f"{section}: {status}")
