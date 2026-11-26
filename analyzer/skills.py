# def extract_skills(text):
#     """Identify technical skills present in the given text."""
#     # Temporary dummy data; Member 3 will implement actual skill detection.
#     if text == "dummy resume text":
#         return{"python","sql"}

#     return{"python","sql","docker","aws"}

from pathlib import Path
import re

def load_data():
    file_path = Path(__file__).parent / "skills.txt"

    with open(file_path, "r") as file:
        skills = file.readlines()
        
    skills = [skill.strip().lower() for skill in skills]
    
    return set(skills)


my_skills = load_data()
# print(my_skills)

def extract_skills(resume_text):
    resume_text = resume_text.lower()
    
    skills = load_data()
    found_skills = set()
    
    for skill in skills:
        pattern = r"\b" + re.escape(skill) + r"\b"
        
        if re.search(pattern, resume_text):
            found_skills.add(skill)
            
    return found_skills

resume = "I have experience with Python, SQL, Pandas, Machine Learning and JavaScript."
print(extract_skills(resume))
