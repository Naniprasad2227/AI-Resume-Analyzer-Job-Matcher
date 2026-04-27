from __future__ import annotations

from dataclasses import dataclass
import re
from typing import List


ACTION_VERBS = {
    "built",
    "designed",
    "implemented",
    "optimized",
    "developed",
    "created",
    "led",
    "improved",
    "automated",
    "delivered",
    "deployed",
}

PROBLEM_SOLVING_TERMS = {
    "debug",
    "optimized",
    "improved",
    "scaled",
    "resolved",
    "fixed",
    "analyzed",
    "algorithm",
    "performance",
    "latency",
    "reliability",
}

SECTION_HINTS = {"skills", "experience", "projects", "education"}


@dataclass
class EvaluationResult:
    score: int
    verdict: str
    strengths: List[str]
    weaknesses: List[str]
    skills_present: List[str]
    missing_skills: List[str]
    suggestions: List[str]
    ats_feedback: List[str]


def _normalize_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _extract_required_skills(job_skills: str) -> List[str]:
    if not job_skills:
        return []
    tokens = re.split(r"[\n,;/|]+", job_skills)
    cleaned = []
    seen = set()
    for token in tokens:
        value = _normalize_spaces(token).lower()
        if not value:
            continue
        if value in seen:
            continue
        seen.add(value)
        cleaned.append(value)
    return cleaned


def _skill_present(resume_lower: str, skill: str) -> bool:
    # Match whole words for short tokens while allowing multi-word phrases.
    if " " in skill:
        return skill in resume_lower
    pattern = rf"\b{re.escape(skill)}\b"
    return bool(re.search(pattern, resume_lower))


def evaluate_resume(job_role: str, resume_text: str, job_skills: str) -> EvaluationResult:
    role = _normalize_spaces(job_role)
    resume = resume_text or ""
    resume_lower = resume.lower()
    required_skills = _extract_required_skills(job_skills)
    role_terms = [term for term in re.split(r"\W+", role.lower()) if len(term) > 2]

    present = [skill for skill in required_skills if _skill_present(resume_lower, skill)]
    missing = [skill for skill in required_skills if skill not in present]

    # Scoring buckets aligned with recruiter-style resume screening.
    technical_score = int((len(present) / len(required_skills)) * 45) if required_skills else 0

    project_signals = len(re.findall(r"\b(project|capstone|internship|freelance|deployment)\b", resume_lower))
    project_score = min(20, project_signals * 4)

    problem_signals = sum(1 for term in PROBLEM_SOLVING_TERMS if term in resume_lower)
    problem_score = min(15, problem_signals * 2)

    section_hits = sum(1 for section in SECTION_HINTS if section in resume_lower)
    section_score = min(8, section_hits * 2)

    role_hits = sum(1 for term in role_terms if term in resume_lower)
    role_score = min(8, role_hits * 2)

    bullet_lines = [line.strip(" -\t") for line in resume.splitlines() if line.strip().startswith(("-", "*", "•"))]
    action_bullets = sum(1 for line in bullet_lines if line.split(" ", 1)[0].lower() in ACTION_VERBS)
    metric_bullets = sum(1 for line in bullet_lines if re.search(r"\b\d+%|\b\d+[kKmM]?\b", line))
    clarity_score = min(12, action_bullets + metric_bullets)

    total_score = max(
        0,
        min(100, technical_score + project_score + problem_score + section_score + role_score + clarity_score),
    )

    if total_score >= 75:
        verdict = "Shortlist"
    elif total_score >= 50:
        verdict = "Needs Improvement"
    else:
        verdict = "Reject"

    strengths: List[str] = []
    weaknesses: List[str] = []

    if required_skills and len(present) >= max(2, len(required_skills) // 2):
        strengths.append("Good alignment with the required technical skill stack")
    if project_score >= 12:
        strengths.append("Projects and practical work indicate implementation capability")
    if problem_score >= 8:
        strengths.append("Resume reflects problem-solving and optimization mindset")
    if clarity_score >= 7:
        strengths.append("Bullet points show measurable impact and clear action")
    if section_score >= 6:
        strengths.append("Resume structure is ATS-friendly with core sections present")
    if role_score >= 4:
        strengths.append("Experience appears relevant to the target role scope")

    if required_skills and len(missing) > len(present):
        weaknesses.append("Several role-critical skills are missing or not explicitly mentioned")
    if project_score < 10:
        weaknesses.append("Project experience lacks depth or role-specific complexity")
    if problem_score < 6:
        weaknesses.append("Limited evidence of debugging, optimization, or analytical problem-solving")
    if clarity_score < 6:
        weaknesses.append("Bullets need stronger action verbs and quantified outcomes")
    if section_score < 6:
        weaknesses.append("ATS readability can improve with clearer section labeling and keyword density")
    if role and role_score < 4:
        weaknesses.append("Role-specific keywords and domain context are not sufficiently visible")

    suggestions = [
        "Tailor the Skills and Projects sections to mirror the exact job requirements and terminology",
        "Rewrite project bullets using action + technology + impact format, including quantifiable metrics",
        "Add missing required skills through focused projects, certifications, or practical coursework",
    ]

    ats_feedback = [
        "Use exact keyword variants from the job description across Skills, Experience, and Projects sections",
        "Keep section titles standard (Skills, Experience, Projects, Education) and avoid graphics-heavy formatting",
    ]

    while len(strengths) < 3:
        strengths.append("Resume demonstrates foundational potential for the target role")
    while len(weaknesses) < 3:
        weaknesses.append("Further role-specific evidence is needed to improve shortlist readiness")

    skills_present = present[:8]
    missing_skills = missing[:8]

    return EvaluationResult(
        score=total_score,
        verdict=verdict,
        strengths=strengths[:3],
        weaknesses=weaknesses[:3],
        skills_present=skills_present if skills_present else ["N/A"],
        missing_skills=missing_skills if missing_skills else ["N/A"],
        suggestions=suggestions,
        ats_feedback=ats_feedback,
    )


def format_evaluation(result: EvaluationResult) -> str:
    lines = [
        f"Score: {result.score}/100",
        "",
        f"Final Verdict: {result.verdict}",
        "",
        "Strengths:",
    ]
    lines.extend(f"- {item}" for item in result.strengths)

    lines.append("")
    lines.append("Weaknesses:")
    lines.extend(f"- {item}" for item in result.weaknesses)

    lines.append("")
    lines.append("Skills Present:")
    lines.extend(f"- {item}" for item in result.skills_present)

    lines.append("")
    lines.append("Missing Skills:")
    lines.extend(f"- {item}" for item in result.missing_skills)

    lines.append("")
    lines.append("Suggestions:")
    lines.extend(f"- {item}" for item in result.suggestions)

    lines.append("")
    lines.append("ATS Feedback:")
    lines.extend(f"- {item}" for item in result.ats_feedback)

    return "\n".join(lines)
