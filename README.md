# Applicant Tracking System - Resume Evaluator

A complete ATS-style resume analysis project with both CLI and web interface.

## Features

- Role-based scoring from `0-100`
- Required skills match vs missing skills analysis
- Strengths and weaknesses summary for recruiter review
- ATS keyword and structure feedback
- Output format aligned with your required template

## Project Structure

- `ats_evaluator.py` - Core evaluation and scoring logic
- `main.py` - Command-line interface
- `app.py` - Streamlit web interface
- `requirements.txt` - Python dependency list

## Setup

1. Create and activate virtual environment (optional if already active).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run (CLI)

```bash
python main.py --job-role "Software Engineer" --job-skills "Python, Data Structures, Algorithms, SQL, APIs" --resume-text "Skills: Python, SQL, REST APIs..."
```

Or interactive mode:

```bash
python main.py
```

## Run (Web App)

```bash
streamlit run app.py
```

Then open the local URL shown in terminal.

## Expected Output Format

The evaluator returns:

- `Score: <number>/100`
- `Final Verdict: <Shortlist / Needs Improvement / Reject>`
- `Strengths`
- `Weaknesses`
- `Skills Present`
- `Missing Skills`
- `Suggestions`
- `ATS Feedback`
# AI-Resume-Analyzer-Job-Matcher
