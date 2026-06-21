# utils/skill_analyzer.py

TECH_SKILLS = [
    "python",
    "java",
    "c++",
    "sql",
    "tensorflow",
    "pytorch",
    "machine learning",
    "deep learning",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "git",
    "mongodb",
    "flask",
    "streamlit"
]

SOFT_SKILLS = [
    "communication",
    "leadership",
    "teamwork",
    "problem solving",
    "adaptability",
    "critical thinking"
]

def extract_skills(text):

    text = text.lower()

    tech = []
    soft = []

    for skill in TECH_SKILLS:
        if skill in text:
            tech.append(skill)

    for skill in SOFT_SKILLS:
        if skill in text:
            soft.append(skill)

    return tech, soft