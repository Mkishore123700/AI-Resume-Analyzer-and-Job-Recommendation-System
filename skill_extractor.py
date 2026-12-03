from text_cleaner import clean_text

SKILL_CATEGORIES = {
    "Programming": ["python", "java", "javascript", "c++", "c#", "sql"],
    "Data & ML": ["machine learning", "deep learning", "nlp", "computer vision",
                  "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
                  "opencv", "yolo", "statistics", "data analysis"],
    "Web & APIs": ["html", "css", "react", "flask", "django", "fastapi", "rest api", "apis"],
    "Databases": ["mysql", "sqlite", "postgresql", "mongodb"],
    "Cloud & Tools": ["docker", "git", "github", "aws", "azure", "power bi",
                      "excel", "tableau", "linux", "mlflow", "hugging face",
                      "transformers", "rag", ".net"]
}

def extract_skills(text):
    cleaned = clean_text(text)
    found = {}
    for category, skills in SKILL_CATEGORIES.items():
        matches = [skill for skill in skills if skill in cleaned]
        if matches:
            found[category] = sorted(set(matches))
    return found

def flatten_skills(grouped):
    return sorted({skill for skills in grouped.values() for skill in skills})
