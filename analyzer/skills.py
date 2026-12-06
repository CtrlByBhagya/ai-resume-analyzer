from pathlib import Path
import re

def load_data():
    file_path = Path(__file__).parent / "skills.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        skills = file.readlines()
        
    skills = [skill.strip().lower() for skill in skills if skill.strip()]
    
    return set(skills)


def extract_skills(resume_text):
    if not isinstance(resume_text, str) or not resume_text.strip():
        return set()

    resume_text = resume_text.lower()
    
    skills = load_data()
    found_skills = set()
    
    for skill in skills:

        if skill == "c":
            pattern = r"(?<!\w)c(?![\w+#])"
        else:
            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text):
            found_skills.add(skill)
            
    return found_skills