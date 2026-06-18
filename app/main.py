from pathlib import Path

from fastapi import FastAPI,UploadFile,File,HTTPException,Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.services.text_extractor import extract_text_from_file
from app.services.skill_extractor import compare_skills
from app.services.feedback_generator import generate_feedback
from app.services.similarity_scorer import calculate_similarity_score
from app.services.ats_scorer import final_ats

app = FastAPI(title="ATS Resume Parser")
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/")
def home():
    return {"message": "ATS Resume Parser API is running"}


@app.get("/app")
def frontend(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/score")
async def upload(
    resume:UploadFile=File(...),
    job_description:UploadFile=File(...)
):
    validate_file(resume)
    validate_file(job_description)
    text= await extract_text_from_file(resume)
    jd=await extract_text_from_file(job_description)

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Could not extract text from resume. Please upload a text-based PDF, DOCX, or TXT file."
        )

    if not jd.strip():
        raise HTTPException(
            status_code=400,
            detail="Could not extract text from job description. Please upload a text-based PDF, DOCX, or TXT file."
        )

    comparison=compare_skills(text,jd)
    similarity=calculate_similarity_score(text,jd)
    skill_score=comparison["ats_score"]
    final_ats_score=final_ats(skill_score,similarity)
    final_ats_score=round(final_ats_score,2)
    feedback=generate_feedback(comparison["missing_skills"],final_ats_score)

    return{
        "message":"Files uploaded successfully",
        "resume_filename":resume.filename,
        "job_description":job_description.filename,
        "ats_score":final_ats_score,
        "skill_score":skill_score,
        "keyword_similarity_score":similarity,
        "matched_skills":comparison["matched_skills"],
        "missing_skills":comparison["missing_skills"],
        "resume_skills":comparison["resume_skills"],
        "jd_skills":comparison["jd_skills"],
        "feedback":feedback
    }

def validate_file(file: UploadFile):
    if not file.filename.lower().endswith((".pdf",".docx",".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX, and TXT files are supported"
        )
