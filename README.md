# AI Resume Analyzer and Job Recommendation System

## Overview
A Python + Streamlit educational application that extracts text from PDF/DOCX resumes, identifies job-related skills, compares the resume with a small job-role dataset using TF-IDF and cosine similarity, recommends roles, highlights skill gaps and creates a rule-based learning roadmap.

## Features
- PDF and DOCX resume upload and text extraction
- Text normalization and keyword-based skill extraction
- Seven sample job roles in `data/job_roles.csv`
- TF-IDF vectors and cosine-similarity role ranking
- Top-three role recommendations
- Target-role skill-gap analysis
- Rule-based learning roadmap
- Downloadable plain-text analysis summary

## Project structure
```text
AI_Resume_Analyzer_Project/
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── requirements.txt
├── README.md
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
└── tests/
    └── test_cases.csv
```

## Run in VS Code (Windows)
1. Extract the ZIP file.
2. Open the extracted `AI_Resume_Analyzer_Project` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   `py -m venv .venv`
5. Activate it:
   PowerShell: `.venv\Scripts\Activate.ps1`
   Command Prompt: `.venv\Scripts\activate.bat`
6. Install dependencies:
   `python -m pip install -r requirements.txt`
7. Start the app:
   `python -m streamlit run app.py`
8. Open the local URL shown in the terminal (normally http://localhost:8501).

## Google Colab notebook
Open `AI_Resume_Analyzer_Core.ipynb` in Google Colab. Run cells from top to bottom and upload a PDF/DOCX resume when prompted. The notebook implements the core extraction, skill detection, matching and gap analysis pipeline.

## Matching method
TF-IDF converts resume and job-role text into numerical vectors. Cosine similarity estimates how similar the vectors are. The score is a text-similarity estimate, not a probability of employment or a recruiter decision.

## Limitations and responsible use
- Keyword matching may miss synonyms or skills expressed differently.
- PDF extraction may not work well for scanned/image-only documents.
- The job-role dataset is a small manually curated example and should be expanded for real use.
- Match scores are estimates and must not be used for automatic hiring or rejection.
- The system is designed to evaluate job-related skills only, not protected personal attributes.
- Uploaded resumes are processed in the app session; do not upload confidential resumes to a public deployment.

## Architecture
Resume upload → text extraction → text cleaning → skill extraction → job-role dataset → TF-IDF/cosine similarity → ranked roles → skill gaps → learning roadmap.
