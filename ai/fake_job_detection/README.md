# Fake Job Detection

## Overview
Fake Job Detection is an AI and Machine Learning component of JobShield AI. It identifies potentially fraudulent job postings using Natural Language Processing (NLP) and Machine Learning.

## Dataset
- Dataset: Real or Fake Job Posting
- Total Records: 17,880
- Legitimate Jobs: 17,014
- Fraudulent Jobs: 866
- Training Data: 14,304
- Testing Data: 3,576

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Linear Support Vector Machine (SVM)
- Matplotlib
- Joblib

## Machine Learning Workflow
1. Data Exploration
2. Data Preprocessing
3. Text Cleaning and Feature Extraction
4. TF-IDF Vectorization
5. Model Training
6. Model Comparison
7. Model Evaluation
8. Job Posting Prediction

## Model Performance

### Logistic Regression
- Accuracy: 98.69%
- Fraud Precision: 83%
- Fraud Recall: 92%
- Fraud F1-score: 87%

### Linear SVM
- Accuracy: 99.33%
- Fraud Precision: 97%
- Fraud Recall: 89%
- Fraud F1-score: 93%

**Selected Model:** Linear SVM

Linear SVM was selected based on its higher accuracy, precision, and F1-score. Logistic Regression achieved higher fraud recall.

## Confusion Matrix

| | Predicted Legitimate | Predicted Fraudulent |
|---|---:|---:|
| Actual Legitimate | 3398 | 5 |
| Actual Fraudulent | 19 | 154 |

## Project Structure

```text
fake_job_detection/
├── dataset/
├── notebooks/
├── models/
├── reports/
├── preprocessing.py
├── eda.py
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

Train models:

```bash
python train.py
```

Evaluate the model:

```bash
python evaluate.py
```

Predict a job posting:

```bash
python predict.py
```

## Limitations
- The model is trained on a specific dataset and may not generalize to every job market.
- Model predictions are not guaranteed proof of fraud.
- More diverse and recent job posting data can improve reliability.
- The current model uses TF-IDF and traditional machine learning rather than contextual language understanding.

## Disclaimer
Predictions should be treated as risk indicators, not definitive judgments about an employer or job posting.

## Part of JobShield AI
Fake Job Detection is one of the AI components of JobShield AI, a project designed to help job seekers identify suspicious job opportunities.