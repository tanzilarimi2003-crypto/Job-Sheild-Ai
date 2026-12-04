# Career Recommendation System

## Overview

The Career Recommendation System analyzes a user's technical skills and recommends suitable career paths based on skill matching.

It identifies missing skills, calculates career matching scores, suggests relevant tools, and generates a personalized learning roadmap.

This is an initial rule-based recommendation system that uses a curated career knowledge base.

## Features

- User Skill Analysis
- Career Path Recommendation
- Career Matching Score
- Missing Skill Identification
- Personalized Learning Roadmap
- Recommended Technologies and Tools

## Technologies Used

- Python
- Pandas
- JSON
- Regular Expressions

## Career Paths Supported

1. Frontend Developer
2. Backend Developer
3. Full Stack Developer
4. Data Analyst
5. Data Scientist
6. Machine Learning Engineer
7. DevOps Engineer
8. Cybersecurity Analyst
9. QA/SQA Engineer
10. UI/UX Designer

## Recommendation Method

The system compares user skills against the required skills of each career.

**Career Match Score:**

Match Score = (Matched Skills / Total Required Skills) × 100

The system ranks careers based on their matching scores.

## Learning Roadmap

The system identifies missing skills for each recommended career and generates a basic learning roadmap based on those gaps.

## Project Structure

```text
career_recommendation/
│
├── dataset/
│   ├── career_skills_dataset.csv
│   └── processed_career_skills_dataset.csv
│
├── models/
│   └── career_knowledge_base.json
│
├── reports/
│   └── evaluation_report.txt
│
├── notebooks/
│
├── preprocessing.py
├── train.py
├── evaluate.py
├── predict.py
├── requirements.txt
└── README.md
```

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Preprocess the dataset:

```bash
python preprocessing.py
```

Build the career knowledge base:

```bash
python train.py
```

Evaluate the knowledge base:

```bash
python evaluate.py
```

Run career recommendations:

```bash
python predict.py
```

## Evaluation

- Total Career Paths: 10
- Valid Career Paths: 10
- Duplicate Career Paths: 0
- Knowledge Base Validation: 100%

The validation score measures knowledge base completeness and consistency. It does not represent recommendation accuracy.

## Limitations

- Uses a predefined career knowledge base.
- Skill matching is based on exact keyword matching.
- Career scores are heuristic matching scores, not probabilities.
- Career recommendations depend on the quality and coverage of the predefined skills.
- The learning roadmap is a basic list of missing skills.

## Future Improvements

- NLP-based skill extraction
- More comprehensive career knowledge base
- Skill importance weighting
- Personalized learning resources
- Real-world career recommendation evaluation
- Integration with the JobShield AI backend

## Disclaimer

Career recommendations are informational suggestions and should not be treated as guaranteed career outcomes.