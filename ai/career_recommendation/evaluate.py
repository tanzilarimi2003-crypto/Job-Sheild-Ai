import json
import os

MODEL_PATH = "models/career_knowledge_base.json"

# Load knowledge base
with open(MODEL_PATH, "r", encoding="utf-8") as file:
    careers = json.load(file)

print("\n===== CAREER KNOWLEDGE BASE EVALUATION =====")

total_careers = len(careers)

career_names = [
    career["career_path"]
    for career in careers
]

# Check duplicate careers
duplicate_count = len(career_names) - len(set(career_names))

# Check required fields
valid_careers = 0

for career in careers:

    if (
        career["career_path"]
        and career["required_skills"]
        and career["description"]
        and career["recommended_tools"]
    ):
        valid_careers += 1

# Calculate validation percentage
validation_score = (valid_careers / total_careers) * 100

print("Total Careers:", total_careers)
print("Valid Careers:", valid_careers)
print("Duplicate Careers:", duplicate_count)
print(f"Knowledge Base Validation: {validation_score:.2f}%")

# Final evaluation
if valid_careers == total_careers and duplicate_count == 0:
    print("\nEvaluation Status: PASSED")
else:
    print("\nEvaluation Status: NEEDS IMPROVEMENT")

# Save evaluation report
os.makedirs("reports", exist_ok=True)

with open(
    "reports/evaluation_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("CAREER KNOWLEDGE BASE EVALUATION\n")
    file.write(f"Total Careers: {total_careers}\n")
    file.write(f"Valid Careers: {valid_careers}\n")
    file.write(f"Duplicate Careers: {duplicate_count}\n")
    file.write(f"Validation Score: {validation_score:.2f}%\n")

print("\nEvaluation report saved.")