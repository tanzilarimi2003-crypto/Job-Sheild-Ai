# JobShield AI - CV Analysis

## Overview
The CV Analysis component extracts information from PDF and DOCX resumes and identifies relevant skills, education indicators, and experience indicators.

It also provides basic CV improvement suggestions and checks whether important CV sections are present.

## Features
- PDF CV text extraction
- DOCX CV text extraction
- Automatic skill detection
- Education keyword detection
- Experience keyword detection
- CV improvement suggestions
- CV completeness check

## Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- PyPDF2
- Python-docx
- Regular Expressions

## Project Structure
```text
cv_analysis/
├── dataset/
├── models/
├── reports/
├── notebooks/
├── cv_reader.py
├── preprocessing.py
├── train.py
├── evaluate.py
├── predict.py
├── requirements.txt
└── README.md
```

## How It Works
1. The user provides a PDF or DOCX CV file path.
2. The CV Reader extracts text from the document.
3. The skill extractor identifies predefined technical and business skills.
4. Education and experience indicators are identified using keywords.
5. The system generates basic improvement suggestions.
6. The completeness checker checks for important CV sections.

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run preprocessing:

```bash
python preprocessing.py
```

Run model training:

```bash
python train.py
```

Run evaluation:

```bash
python evaluate.py
```

Run CV analysis:

```bash
python predict.py
```

Enter a PDF or DOCX file path when prompted.

## Current Testing
Tested using a PDF CV.

- PDF text extraction successful
- 39 skills detected in the sample CV
- Education indicators detected
- Experience indicators detected
- CV completeness check successful

## Limitations
- Skill detection uses a predefined keyword dictionary.
- Education and experience detection are keyword-based.
- Suggestions are based on basic rules.
- Scanned PDFs may require OCR.
- The current ML model is a baseline and needs a larger, more diverse dataset for reliable evaluation.

## Future Improvements
- Advanced NLP-based skill extraction
- Experience duration calculation
- Education qualification extraction
- ATS compatibility analysis
- Job-specific CV matching
- AI-powered CV scoring
