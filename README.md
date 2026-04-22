# Python_Resume-Analyzer-Job-Matcher

A Python-based Resume Analyzer that extracts skills from resumes and compares them with job descriptions to calculate a match score and suggest missing skills.

# About the Project
This project analyzes the resume uploaded against the job description uploaded and gives percentage regarding how well they have matched.
The System
- Extracts text from resumes (PDF)
- Identifies technical skills using NLP
- Matches resume skills with job description skills
- Calculates resume match percentage
- Suggests missing skills to learn

---

# Features

- PDF Resume Text Extraction
- Skill Extraction using NLP
- Resume vs Job Description Matching
- Match Score Calculation
- Missing Skill Suggestions
- Scalable Extractor Design
- Multi-word Skill Detection

---

# Built With

- Python
- spaCy
- PyPDF / pdfplumber
- JSON
---


# Project Structure

```bash
resume_analyzer/
│
├── main.py
├── parser.py
├── base_extractor.py
├── skill_extractor.py
├── normalizer.py
├── pdfplumber_extractor.py
├── matcher.py
├── skills.json
```
---

# Getting Started
# Prerequisites

```bash
pip install spacy
pip install pdfplumber
```

Download spaCy model:

```bash
python -m spacy download en_core_web_sm
```

---

# Installation
Clone the repository

```bash
git clone https://github.com/alalanithyareddy111/Python_Resume-Analyzer-Job-Matcher.git
```

Move into project folder
```bash
cd Python_Resume-Analyzer-Job-Matcher
```

Run the project
```bash
python main.py
```


---


# Usage

- Enter the PDF path of the resume or paste the resume text
- Press Enter
- Paste the job description in text format
- Press Enter twice to finish input
- The system will display:
  - Extracted skills
  - Match percentage
  - Missing skills suggestions


