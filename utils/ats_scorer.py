# utils/ats_scorer.py

def calculate_ats_score(resume):

    score = 0

    if len(resume["skills"]) > 5:
        score += 20

    if resume["education"]:
        score += 15

    if resume["experience"]:
        score += 20

    if resume["projects"]:
        score += 15

    if resume["certifications"]:
        score += 10

    score += min(len(resume["skills"]) * 2, 20)

    return min(score, 100)