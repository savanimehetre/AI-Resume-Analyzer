def extract_skills(resume_text):

    skills_list = [
        "Python",
        "Java",
        "C++",
        "Machine Learning",
        "Deep Learning",
        "Artificial Intelligence",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Data Science",
        "NLP",
        "TensorFlow",
        "Scikit-learn"
    ]

    found_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return found_skills