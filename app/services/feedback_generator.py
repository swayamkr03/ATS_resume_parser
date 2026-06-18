def generate_feedback(missing_skills: list[str], ats_score: float) -> list[str]:
    feedback = []

    if ats_score >= 80:
        feedback.append("Your resume is a strong match for this job description.")
    elif ats_score >= 60:
        feedback.append("Your resume has a moderate match with this job description.")
    else:
        feedback.append("Your resume has a low match with this job description.")

    if missing_skills:
        missing_text = ", ".join(missing_skills[:8])
        feedback.append(
            f"You are missing {len(missing_skills)} job-specific skill(s): {missing_text}."
        )
        feedback.append(
            "If you have experience with these skills, add them naturally in your Skills, Projects, or Experience sections."
        )
    else:
        feedback.append("Your resume includes all detected job-specific skills from the job description.")

    if ats_score < 80:
        feedback.append(
            "Use more job-description keywords where they truthfully match your experience."
        )
        feedback.append(
            "Add measurable achievements, such as impact, scale, response time, accuracy, or performance improvements."
        )

    return feedback
