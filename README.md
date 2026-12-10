# Resume Analyzer

A web-based application that compares a candidate's resume with a job description to identify relevant skills and calculate a similarity score.

It uses classical NLP (TF-IDF and cosine similarity) and a keyword-based skill matcher. It does not use a trained machine learning model.

## Features

- Upload resumes in PDF and DOCX formats.
- Extract readable text from uploaded resumes.
- Identify skills in resumes and job descriptions.
- Calculate a similarity score using TF-IDF and cosine similarity.
- Display matched and missing skills.
- Validate uploaded files and handle invalid or unreadable documents.
- Restrict file uploads to a maximum of 5 MB.

## Technologies Used

- **Python (tested on 3.14.4):** Core programming language.
- **Flask:** Backend web framework.
- **HTML and CSS:** Frontend structure and styling.
- **Jinja2:** Dynamic HTML templates.
- **scikit-learn:** TF-IDF vectorization and cosine similarity.
- **pypdf:** PDF text extraction.
- **python-docx:** DOCX text extraction.
- **pytest:** Automated testing.

## Project Structure

```text
ai-resume-analyzer/
├── analyzer/
│   ├── __init__.py
│   ├── extract.py
│   ├── similarity.py
│   ├── skills.py
│   └── skills.txt
├── dummy_resume/
│   └── Resume1.txt ... Resume10.txt
├── job_description/
│   └── Job Description1.txt ... Job Description10.txt
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   ├── results.html
│   └── success.html
├── tests/
│   ├── test_app.py
│   ├── test_similarity.py
│   └── test_skills.py
├── app.py
├── evaluate.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/CtrlByBhagya/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Create a virtual environment

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install project dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## How to Use

1. Open the Resume Analyzer application.
2. Upload a resume in PDF or DOCX format.
3. Paste the relevant job description.
4. Submit the form.
5. View the similarity score, matched skills, and missing skills.

## How It Works

The application follows these steps:

1. **Resume Upload:** The user uploads a resume in PDF or DOCX format.
2. **Text Extraction:** The application extracts readable text using pypdf or python-docx.
3. **Skill Extraction:** The application identifies skills using a predefined list stored in `analyzer/skills.txt`.
4. **Similarity Calculation:** TF-IDF converts the resume and job description into numerical representations. Cosine similarity measures the similarity between them.
5. **Results:** The application displays the similarity percentage, matched skills, and missing skills.

### Skill Matching

The skill extraction module uses case-insensitive, whole-word matching to identify skills. Special handling is included for skill names such as C, C++, C#, Java, and JavaScript to reduce incorrect matches.

The predefined skill list can be updated in:

```text
analyzer/skills.txt
```

## Testing

Pytest is installed separately from the main project dependencies.

Install pytest:

```bash
python -m pip install pytest
```

Run the automated test suite:

```bash
python -m pytest -v
```

The tests cover application input validation, similarity calculation, and skill extraction.

## Evaluation

The evaluation script compares 10 matching resume-job description pairs and 10 mismatched pairs using the team's sample dataset.

Run the evaluation script:

```bash
python evaluate.py
```

### Evaluation Results

| Evaluation category | Number of pairs | Average similarity |
|---|---:|---:|
| Matching pairs | 10 | 42.91% |
| Mismatched pairs | 10 | 11.53% |

These results show that the sample matching pairs received higher similarity scores than the mismatched pairs. The evaluation uses a small sample dataset written by the team and does not prove real-world hiring accuracy.

## Limitations

- Only text-based PDFs and DOCX files are supported.
- Scanned PDFs requiring OCR are not supported.
- Skill extraction depends on a predefined keyword list.
- Matching is keyword-based. It does not understand context, synonyms, or proficiency levels.
- TF-IDF measures word overlap, not meaning. Two texts expressing the same idea in different words may receive a low score.
- The similarity score measures textual similarity, not a candidate's actual suitability or probability of being hired.
- Evaluation uses a small sample dataset written by the team.

## Future Improvements

- Expand the skill database.
- Improve contextual skill matching.
- Add OCR support for scanned resumes.
- Improve evaluation using larger datasets and additional metrics.
- Explore deployment using cloud platforms.

## Team Members

| Name | Role and contribution |
|---|---|
| Bhagyashree | Team Lead – Flask application, similarity engine, integration, and testing |
| Mahi Singh | PDF and DOCX text extraction |
| Harsh Saxena | Skill extraction, skill list, sample datasets, and report outline |

## Disclaimer

This project is developed for academic purposes. Its similarity score is intended to assist resume comparison and should not be treated as a final hiring decision.
