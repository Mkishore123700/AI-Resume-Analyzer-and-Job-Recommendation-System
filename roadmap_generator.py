ROADMAP = {
    "python": "Revise Python fundamentals, functions, OOP and file handling.",
    "sql": "Practice SELECT, JOIN, GROUP BY and subqueries.",
    "pandas": "Learn data cleaning, filtering, grouping and dataframes.",
    "power bi": "Build an interactive dashboard using a sample dataset.",
    "machine learning": "Study supervised learning, model evaluation and feature engineering.",
    "scikit-learn": "Practice preprocessing, pipelines and model evaluation.",
    "fastapi": "Create and test REST endpoints for a Python application.",
    "docker": "Containerize a small Python application.",
    "deep learning": "Learn neural networks and train a small model.",
    "nlp": "Practice tokenization, text classification and embeddings.",
    "transformers": "Explore pretrained transformer models and fine-tuning basics.",
    "hugging face": "Use the Transformers library and model hub.",
    "opencv": "Practice image reading, filtering and object detection basics.",
    "cnn": "Study convolution, pooling and image classification.",
    "yolo": "Run an object-detection example and evaluate its output.",
    "llm": "Learn prompt design, model limitations and evaluation.",
    "rag": "Build a small retrieval-augmented question-answering prototype.",
    "apis": "Learn HTTP methods, JSON and API authentication basics.",
    "rest api": "Build and test a REST API.",
    "docker": "Create a Dockerfile and run a container locally.",
    "mlflow": "Track a small experiment and compare model runs.",
    "cloud deployment": "Deploy a small app and review logs and configuration."
}

def generate_roadmap(missing_skills):
    if not missing_skills:
        return ["Your resume includes the listed skills for this role. Keep strengthening them with projects."]
    return [f"{skill.title()}: {ROADMAP.get(skill.lower(), 'Study the fundamentals and complete a small hands-on project.')}"
            for skill in missing_skills]
