# Automated Resume Screening Tool

## Project Overview

The Automated Resume Screening Tool is a Python-based NLP and Machine Learning project designed to automate the resume shortlisting process used in recruitment systems.

The system reads resumes in PDF, DOCX, and TXT formats, extracts relevant information, compares resumes with a job description, calculates similarity scores using TF-IDF and Cosine Similarity, ranks candidates, and generates shortlisted candidate reports automatically.

This project simulates the working of modern ATS (Applicant Tracking Systems) used by recruiters and HR teams.

---

# Problem Statement

Recruiters often receive hundreds or thousands of resumes for a single job role.

Manual resume screening:

- Takes a lot of time
- Is repetitive
- Can lead to human error
- Makes shortlisting inefficient

This project solves the problem by automatically:

- Extracting resume text
- Identifying required skills
- Comparing resumes with job requirements
- Ranking candidates
- Generating shortlist reports

---

# Industry Relevance

Modern HR Tech companies and ATS platforms use automated screening systems to reduce hiring time and improve recruitment efficiency.

This project demonstrates concepts used in:

- HR Analytics
- NLP Systems
- AI Recruitment Tools
- Resume Ranking Systems
- Applicant Tracking Systems (ATS)

Industry applications include:

- Campus Hiring
- Resume Filtering
- Talent Acquisition
- Candidate Ranking
- Internal Hiring Systems

---

# Features

- Resume Parsing
- PDF Resume Extraction
- DOCX Resume Extraction
- TXT Resume Extraction
- Text Cleaning
- Skill Extraction
- TF-IDF Vectorization
- Cosine Similarity Matching
- Resume Ranking
- Candidate Shortlisting
- CSV Report Generation
- Graph Visualization
- Streamlit Dashboard
- Automatic Output Saving

---

# Tech Stack

## Programming Language

- Python

## Libraries Used

- Pandas
- NumPy
- Scikit-learn
- PyPDF2
- python-docx
- Matplotlib
- Streamlit

## Concepts Used

- Natural Language Processing (NLP)
- TF-IDF
- Cosine Similarity
- Text Cleaning
- Resume Ranking
- Data Visualization

---

# Folder Structure

```text
Automated-Resume-Screening-Tool/
│
├── resumes/
│   └── resume3.txt
│
├── data/
│   ├── job_description.txt
│   └── required_skills.txt
│
├── outputs/
│   ├── resume_screening_results.csv
│   └── shortlisted_candidates.csv
│
├── images/
│   ├── ranking_table.png
│
├── docs/
│   ├── architecture.md
│   └── workflow.md
│
├── src/
│   ├── extractor.py
│   ├── cleaner.py
│   ├── skills.py
│   ├── scorer.py
│   ├── ranker.py
│   └── utils.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── setup.bat
````

# How to Run the Project

## Step 1 — Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/Automated-Resume-Screening-Tool.git
```

---

## Step 2 — Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 3 — Activate Environment

### Windows

```bash
.\venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## Step 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 5 — Run Main Project

```bash
python main.py
```

---

## Step 6 — Run Dashboard

```bash
streamlit run app.py
```

---

# Sample Output

## Terminal Output

```text
============================================================
      AUTOMATED RESUME SCREENING TOOL
============================================================

FINAL SCREENING RESULTS

      Resume         Score (%)   Skills Matched   Status
Rank
1     resume3.txt      39.48            7        Shortlisted
```

---

# Generated Outputs

The project automatically generates:

## CSV Reports

* resume_screening_results.csv
* shortlisted_candidates.csv

## Graph

* ranking_table.png
---

# Learning Outcomes:

* Resume Parsing Techniques
* Text Preprocessing
* NLP Basics
* TF-IDF Vectorization
* Cosine Similarity
* Resume Ranking Logic
* CSV Report Generation
* Data Visualization
* Streamlit Dashboard Development
* Python Project Structuring
* GitHub Project Documentation

---

# Future Improvements

* Advanced NLP Models
* Semantic Skill Matching
* Resume Entity Extraction
* Experience Calculation
* FastAPI Integration
* Database Support
* AI-Based Recommendation System
* Recruiter Dashboard Enhancements

---

# Conclusion

The Automated Resume Screening Tool successfully demonstrates how Machine Learning and NLP can automate the recruitment shortlisting process.

This project showcases practical implementation of:

* NLP
* Resume Analysis
* Candidate Ranking
* HR Automation
* Python Development

making it highly relevant for:

* Python Developer Roles
* Data Analyst Roles
* HR Tech Roles
* AI/NLP Projects
* Automation Projects

```
```
