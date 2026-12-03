import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skill_extractor import flatten_skills

def load_job_roles(path="data/job_roles.csv"):
    return pd.read_csv(path).fillna("")

def rank_roles(resume_text, grouped_skills, roles_df):
    skills = flatten_skills(grouped_skills)
    resume_profile = (resume_text or "") + " " + " ".join(skills)
    job_texts = roles_df["required_skills"].astype(str).tolist()
    corpus = [resume_profile] + job_texts
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform(corpus)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()
    results = roles_df.copy()
    results["match_score"] = (similarities * 100).round().astype(int)
    return results.sort_values("match_score", ascending=False).reset_index(drop=True)

def role_skill_gap(grouped_skills, required_skills):
    found = set(flatten_skills(grouped_skills))
    required = {s.strip().lower() for s in str(required_skills).split(",") if s.strip()}
    return sorted(found & required), sorted(required - found)
