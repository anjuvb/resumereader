from skills import SKILLS

def extract_skills(text: str):
    text = text.lower()
    extracted_skills = []

    for skill in SKILLS:
        if skill in text:
            extracted_skills.append(skill)

    return list(set(extracted_skills))