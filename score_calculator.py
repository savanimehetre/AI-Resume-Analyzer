def calculate_skill_score(found_skills, required_skills):

    if not required_skills:
        return 0

    matched_skills = [
        skill for skill in required_skills
        if skill in found_skills
    ]

    score = (len(matched_skills) / len(required_skills)) * 100

    return round(score, 2)