from __future__ import annotations

import streamlit as st

from ats_evaluator import evaluate_resume, format_evaluation

st.set_page_config(page_title="ATS Resume Evaluator", page_icon="📄", layout="wide")

st.title("ATS Resume Evaluator")
st.caption("Analyze candidate resumes for role fit, skill gaps, and ATS readiness.")

with st.form("resume_form"):
    job_role = st.text_input("Job Role", placeholder="Software Engineer")
    job_skills = st.text_area(
        "Required Skills (comma-separated)",
        placeholder="Python, Data Structures, Algorithms, SQL, APIs",
        height=90,
    )
    resume_text = st.text_area("Resume Content", height=260, placeholder="Paste the resume text here...")
    submitted = st.form_submit_button("Evaluate Resume")

if submitted:
    if not job_role.strip() or not resume_text.strip() or not job_skills.strip():
        st.error("Please provide Job Role, Required Skills, and Resume Content.")
    else:
        result = evaluate_resume(job_role=job_role, resume_text=resume_text, job_skills=job_skills)
        st.subheader("Evaluation")
        st.text(format_evaluation(result))
