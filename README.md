# ATS Resume Scorer

An ATS-style resume scoring web app built with FastAPI. The project accepts a resume and a job description, extracts text from both files, detects relevant skills, compares the resume against the job description, calculates a match score, and returns improvement feedback.

## Live Demo

Frontend:

```text
https://ats-resume-parser-lsxv.onrender.com/app
```

API health check:

```text
https://ats-resume-parser-lsxv.onrender.com/
```

Swagger docs:

```text
https://ats-resume-parser-lsxv.onrender.com/docs
```

## Features

- Upload resume and job description files
- Validate uploaded files
- Extract text from PDF, DOCX, and TXT files
- Detect technical and professional skills
- Compare resume skills with job description skills
- Identify matched and missing skills
- Calculate skill match score
- Calculate keyword similarity using TF-IDF and cosine similarity
- Generate final ATS score
- Return improvement feedback based on missing skills and score
- Simple browser frontend for uploads and results
- Interactive API testing through FastAPI Swagger docs

## Tech Stack

- Python
- FastAPI
- Uvicorn
- pdfplumber
- python-docx
- scikit-learn
- python-multipart

## Project Structure

```text
ATS_resume_parser/
|
+-- app/
|   +-- __init__.py
|   +-- main.py
|
|   +-- services/
|       +-- __init__.py
|       +-- text_extractor.py
|       +-- skill_extractor.py
|       +-- similarity_scorer.py
|       +-- ats_scorer.py
|       +-- feedback_generator.py
|
|   +-- static/
|       +-- main.js
|       +-- style.css
|
|   +-- templates/
|       +-- index.html
|
+-- render.yaml
+-- Procfile
+-- runtime.txt
+-- requirements.txt
+-- README.md
```

## How It Works

```text
Resume + Job Description
            |
Text extraction
            |
Skill extraction
            |
Resume skills vs JD skills comparison
            |
TF-IDF keyword similarity
            |
Final ATS score
            |
Feedback and missing skill suggestions
```

## Scoring Logic

The final ATS score is calculated using a weighted formula:

```text
Final ATS Score = 70% Skill Match Score + 30% Keyword Similarity Score
```

Skill match score:

```text
Skill Score = matched JD skills / total JD skills * 100
```

Keyword similarity score:

```text
TF-IDF vectors + cosine similarity between resume text and job description text
```

## Installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

## Run The Project

Start the FastAPI server:

```powershell
python -m uvicorn app.main:app --reload
```

Open the API:

```text
http://127.0.0.1:8000
```

Open Swagger docs:

```text
http://127.0.0.1:8000/docs
```

Open the frontend:

```text
http://127.0.0.1:8000/app
```

## API Endpoints

### Health Check

```http
GET /
```

Example response:

```json
{
  "message": "ATS Resume Parser API is running"
}
```

### Score Resume Against Job Description

```http
POST /score
```

Form-data inputs:

```text
resume: PDF, DOCX, or TXT file
job_description: PDF, DOCX, or TXT file
```

Supported file types:

```text
.pdf
.docx
.txt
```

Example response:

```json
{
  "message": "Files uploaded successfully",
  "resume_filename": "resume.pdf",
  "job_description": "job_description.pdf",
  "ats_score": 74.36,
  "skill_score": 66.67,
  "keyword_similarity_score": 92.31,
  "matched_skills": ["python", "fastapi", "sql"],
  "missing_skills": ["aws", "docker"],
  "resume_skills": ["python", "fastapi", "sql", "git"],
  "jd_skills": ["python", "fastapi", "sql", "aws", "docker"],
  "feedback": [
    "Your resume has a moderate match with this job description.",
    "You are missing 2 job-specific skill(s): aws, docker.",
    "If you have experience with these skills, add them naturally in your Skills, Projects, or Experience sections.",
    "Use more job-description keywords where they truthfully match your experience.",
    "Add measurable achievements, such as impact, scale, response time, accuracy, or performance improvements."
  ]
}
```

## Current Limitations

- Skill extraction is based on a predefined skill list
- Does not use a trained NLP model
- Score is an approximation, not an official ATS result
- Scanned image-only PDFs may not extract useful text

## Future Improvements

- Add downloadable ATS report
- Store previous results in a database
- Improve skill extraction using NLP
- Add job role classification
- Add section analysis for skills, education, experience, and projects
- Add semantic similarity using sentence embeddings
- Deploy the API

## Project Status

Core backend is working:

- File upload
- PDF, DOCX, and TXT validation
- PDF, DOCX, and TXT text extraction
- Skill matching
- Keyword similarity
- Final ATS score
- Feedback generation
- Frontend upload page

## Deployment

The app is deployed on Render:

```text
https://ats-resume-parser-lsxv.onrender.com/app
```

Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

If deploying manually, set the web service build command to:

```bash
pip install -r requirements.txt
```
