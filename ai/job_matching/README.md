
# Job Matching

## Overview

Job Matching is an AI-powered component of JobShield AI that evaluates how well a candidate's resume matches a job description.

It uses Natural Language Processing (NLP), Sentence Transformers, semantic similarity, and skill gap analysis to generate a combined job matching score.

## Key Features

- Resume and job description comparison
- Semantic similarity calculation
- Automatic skill extraction
- Matched skills identification
- Missing skills identification
- Skill coverage calculation
- Combined job matching score
- Match recommendations

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Sentence Transformers
- all-MiniLM-L6-v2
- Joblib

## AI Approach

### 1. Semantic Similarity

The pretrained Sentence Transformer model converts resume and job description text into numerical embeddings.

Cosine similarity measures how semantically similar the two embeddings are.

### 2. Skill Extraction

A predefined skill database is used to identify technical skills from resumes and job descriptions.

### 3. Skill Gap Analysis

The system identifies:

- Matched Skills
- Missing Skills
- Required Skills
- Skill Coverage

### 4. Combined Matching Score

The final matching score combines semantic similarity and skill coverage.

Formula:

Final Score = (Semantic Similarity × 0.70) + (Skill Coverage × 0.30)

Current weights are configurable heuristic values and require validation with a larger dataset.

## Match Recommendations

| Score | Recommendation |
|---|---|
| 75% or above | Strong Match |
| 50% to below 75% | Moderate Match |
| Below 50% | Weak Match |

## Dataset

A small demo dataset was created for initial development and testing.

- Total Samples: 15
- Good Match: 9
- Poor Match: 6

The current dataset is not sufficient for reliable real-world model evaluation.

## Model Evaluation

Initial evaluation using a 0.50 cosine similarity threshold:

| Metric | Result |
|---|---:|
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1 Score | 100% |

Confusion Matrix:

```text
[[6 0]
 [0 9]]
```

Note: These results are based on only 15 demo samples. They should not be interpreted as evidence of 100% real-world accuracy.

## Project Structure

```text
job_matching/
│
├── dataset/
│   ├── job_matching_dataset.csv
│   └── processed_job_matching_dataset.csv
│
├── models/
│   ├── sentence_transformer_model/
│   ├── resume_embeddings.npy
│   └── job_embeddings.npy
│
├── reports/
│   ├── matching_results.csv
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

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

### 1. Preprocess Dataset

```bash
python preprocessing.py
```

### 2. Generate Embeddings and Matching Results

```bash
python train.py
```

### 3. Evaluate Matching Results

```bash
python evaluate.py
```

### 4. Run Job Matching Prediction

```bash
python predict.py
```

Enter a candidate resume and job description when prompted.

## Limitations

- The current dataset contains only 15 samples.
- The skill database is predefined and does not cover every technical or non-technical skill.
- Skill extraction currently uses keyword matching.
- Semantic similarity is not the same as actual job suitability.
- The combined scoring weights require validation.
- The system does not yet evaluate experience, education, seniority, or project quality.
- Real-world performance requires testing on a larger and more diverse dataset.

## Future Improvements

- Expand the resume-job matching dataset.
- Add experience and education matching.
- Improve skill extraction using NLP-based methods.
- Support PDF and DOCX resume parsing.
- Add personalized skill recommendations.
- Integrate with the JobShield AI backend.

## Part of JobShield AI

Job Matching is one of the AI components of JobShield AI, designed to help candidates understand their compatibility with job opportunities.
