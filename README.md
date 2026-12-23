# AI Resume Analyzer 🚀

## 1. Project Introduction
AI Resume Analyzer is a Python-based web application that analyzes PDF resumes and compares them with job descriptions.

It helps users identify their skills, find missing skills, and understand how closely their resume matches a job requirement.

## 2. Features
- Upload PDF Resume
- Extract Resume Text
- Automatic Skill Detection
- Job Description Matching
- Resume Match Score
- NLP Text Similarity
- Missing Skills Detection
- Resume Improvement Suggestions
- Download Analysis Report
- Interactive Dashboard

## 3. Technologies Used
- Python
- Streamlit
- Machine Learning
- Natural Language Processing
- Scikit-learn
- PyPDF
- Matplotlib

## 4. Algorithms
- TF-IDF
- Cosine Similarity
- Rule-Based Skill Matching

## 5. Project Structure

```text
AI Resume Analyzer/
├── app.py
├── requirements.txt
├── README.md
└── utils/
    ├── resume_parser.py
    ├── skill_analyzer.py
    └── score_calculator.py
```

## 6. How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## 7. Working Process
1. Upload a PDF resume.
2. Extract text from the resume.
3. Identify technical skills.
4. Enter a job description.
5. Calculate skill matching score.
6. Calculate text similarity using TF-IDF and Cosine Similarity.
7. Display analysis results.
8. Download the report.

## 8. Project Objective
To help users analyze their resumes and identify relevant skills and improvement areas according to job descriptions.

## 9. Future Scope
- Advanced NLP models
- OCR for scanned resumes
- More skill categories
- Resume recommendation system
- User login and analysis history

## 10. Developer
Academic Project: AI Resume Analyzer