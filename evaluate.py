import glob
import re

from analyzer.skills import extract_skills
from analyzer.similarity import similarity_score

# finds all resume and job description text files
resume_files = glob.glob("dummy_resume/*.txt")
job_files = glob.glob("job_description/*.txt")

# sort files according to their numbers
def get_number(filename):
    return int(re.search(r"\d+", filename).group())


resume_files.sort(key=get_number)
job_files.sort(key=get_number)


# read the content of all resume files
resume_texts = []

for file in resume_files:
    with open(file, "r", encoding="utf-8", errors="ignore") as f:
        resume_texts.append(f.read())


# read the content of all job description files
job_texts = []

for file in job_files:
    with open(file, "r", encoding="utf-8", errors="ignore") as f:
        job_texts.append(f.read())

matched_scores = []
# compare each resume with its corresponding job description
for i,(resume,job) in enumerate(zip(resume_texts,job_texts),1):

    # extract skills from both texts
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    # find common skills
    matched_skills = resume_skills & job_skills
    missing_skills = job_skills - resume_skills

    # calculate similarity score
    score = similarity_score(resume, job)
    matched_scores.append(score)


    # display evaluation results
    print(f"\nPair{i}")
    print(f"Similarity Score:{round(score * 100)}%")
    print(f"Matched Skills:{len(matched_skills)} of {len(job_skills)} job skills")
    print(f"Skills Found:{sorted(matched_skills)}")
    print(f"Missing Skills:{sorted(missing_skills)}")

mismatched_scores = []
# evaluate mismatched resume and job description pairs
print("\n========== MISMATCHED PAIRS ==========")

for i, resume in enumerate(resume_texts):

    # selects the next job description, wrapping around at the end
    job = job_texts[(i+1) % len(job_texts)]

    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)


    matched_skills = resume_skills & job_skills
    score = similarity_score(resume, job)
    mismatched_scores.append(score)

    print(f"\nPair{i+1}")
    print(f"Similarity Score:{round(score * 100)}%")
    print(f"Matched Skills:{len(matched_skills)} of {len(job_skills)} job skills")

# calculate average similarity scores
matched_average = sum(matched_scores) / len(matched_scores)
mismatched_average = sum(mismatched_scores) / len(mismatched_scores)

# display average results
print("\n========== EVALUATION SUMMARY ==========")
print(f"Matched pairs average: {matched_average * 100:.2f}%")
print(f"Mismatched pairs average: {mismatched_average * 100:.2f}%")