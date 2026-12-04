import json
import re

MODEL_PATH = "models/career_knowledge_base.json"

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

    results = []

    for career in careers:

        required_skills = set(career["required_skills"])

        matched_skills = user_skills.intersection(required_skills)

        missing_skills = required_skills - user_skills

        if len(required_skills) == 0:
            continue

        score = (len(matched_skills) / len(required_skills)) * 100

        results.append({
            "career_path": career["career_path"],
            "score": score,
            "matched_skills": sorted(matched_skills),
            "missing_skills": sorted(missing_skills),
            "recommended_tools": career["recommended_tools"],
            "description": career["description"]
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results


# User input
print("\n===== CAREER RECOMMENDATION SYSTEM =====")

print("\nEnter your skills separated by commas.")

user_input = input("\nYour Skills: ")

user_skills = clean_skills(user_input)

if not user_skills:

    print("\nNo skills provided. Please try again.")

else:

    recommendations = recommend_careers(user_skills)

    print("\n===== TOP CAREER RECOMMENDATIONS =====")

    for index, result in enumerate(recommendations[:5], start=1):

        print(f"\n{index}. {result['career_path']}")

        print(f"Career Match Score: {result['score']:.2f}%")

        print("Description:", result["description"])

        print("\nMatched Skills:")

        if result["matched_skills"]:
            for skill in result["matched_skills"]:
                print("-", skill)
        else:
            print("- No matching skills found")

        print("\nMissing Skills:")

        if result["missing_skills"]:
            for skill in result["missing_skills"]:
                print("-", skill)
        else:
            print("- No missing skills detected")

        print("\nRecommended Tools:")

        for tool in result["recommended_tools"]:
            print("-", tool)

        print("\n===== PERSONALIZED LEARNING ROADMAP =====")

        if result["missing_skills"]:

            print("Focus on learning these skills:")

            for step, skill in enumerate(result["missing_skills"], start=1):
                print(f"Step {step}: Learn {skill}")

        else:

            print("You have all the required skills for this career.")

        print("-" * 45)