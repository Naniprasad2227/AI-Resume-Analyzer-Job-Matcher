from __future__ import annotations

import argparse
from pathlib import Path

from ats_evaluator import evaluate_resume, format_evaluation


def _read_resume_text(args: argparse.Namespace) -> str:
	if args.resume_text:
		return args.resume_text
	if args.resume_file:
		path = Path(args.resume_file)
		return path.read_text(encoding="utf-8")

	print("Paste resume text. Press Enter twice to finish:")
	lines: list[str] = []
	while True:
		line = input()
		if not line and lines and not lines[-1]:
			break
		lines.append(line)
	return "\n".join(lines).strip()


def main() -> None:
	parser = argparse.ArgumentParser(description="ATS Resume Evaluator")
	parser.add_argument("--job-role", required=False, default="", help="Target role title")
	parser.add_argument("--job-skills", required=False, default="", help="Comma-separated required skills")
	parser.add_argument("--resume-text", required=False, default="", help="Raw resume text")
	parser.add_argument("--resume-file", required=False, default="", help="Path to a resume text file")
	args = parser.parse_args()

	job_role = args.job_role or input("Enter job role: ").strip()
	job_skills = args.job_skills or input("Enter required skills (comma-separated): ").strip()
	resume_text = _read_resume_text(args)

	result = evaluate_resume(job_role=job_role, resume_text=resume_text, job_skills=job_skills)
	print(format_evaluation(result))


if __name__ == "__main__":
	main()

