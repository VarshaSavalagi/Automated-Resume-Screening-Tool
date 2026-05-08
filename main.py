import os
import pandas as pd
import matplotlib.pyplot as plt

from src.extractor import extract_pdf_text
from src.extractor import extract_docx_text
from src.cleaner import clean_text
from src.skills import load_required_skills
from src.skills import extract_skills
from src.scorer import calculate_similarity


# LOAD JOB DESCRIPTION
with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

# LOAD REQUIRED SKILLS
required_skills = load_required_skills()

# RESUME FOLDER
resume_folder = "resumes"

# STORE RESULTS
results = []

print("\n" + "=" * 60)
print("      AUTOMATED RESUME SCREENING TOOL")
print("=" * 60)

# PROCESS RESUMES
for file_name in os.listdir(resume_folder):

    file_path = os.path.join(resume_folder, file_name)

    resume_text = ""

    # PDF
    if file_name.endswith(".pdf"):
        resume_text = extract_pdf_text(file_path)

    # DOCX
    elif file_name.endswith(".docx"):
        resume_text = extract_docx_text(file_path)

    # TXT
    elif file_name.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            resume_text = file.read()

    # CLEAN TEXT
    cleaned_text = clean_text(resume_text)

    # SKILL EXTRACTION
    matched_skills = extract_skills(
        cleaned_text,
        required_skills
    )

    # SIMILARITY SCORE
    score = calculate_similarity(
        cleaned_text,
        job_description
    )

    # SHORTLIST STATUS
    status = "Shortlisted" if score >= 35 else "Rejected"

    # APPEND RESULTS
    results.append({
        "Resume": file_name,
        "Score (%)": round(score, 2),
        "Skills Matched": len(matched_skills),
        "Status": status
    })

# CREATE DATAFRAME
df = pd.DataFrame(results)

# SORT BY SCORE
df = df.sort_values(
    by="Score (%)",
    ascending=False
)

# RESET INDEX
df.reset_index(drop=True, inplace=True)

# ADD RANK COLUMN
df.index = df.index + 1
df.index.name = "Rank"

# DISPLAY RESULTS
print("\nFINAL SCREENING RESULTS\n")
print(df)

# SAVE MAIN REPORT
df.to_csv(
    "outputs/resume_screening_results.csv"
)

# SAVE SHORTLISTED REPORT
shortlisted_df = df[
    df["Status"] == "Shortlisted"
]

shortlisted_df.to_csv(
    "outputs/shortlisted_candidates.csv"
)

print("\nReports Saved Successfully")

# VISUALIZATION
plt.figure(figsize=(10, 6))

bars = plt.bar(
    df["Resume"],
    df["Score (%)"]
)

# ADD SCORE LABELS
for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 1,
        f"{height:.1f}",
        ha='center'
    )

plt.title(
    "Resume Screening Scores",
    fontsize=16,
    fontweight='bold'
)

plt.xlabel("Resume Files")
plt.ylabel("Matching Score (%)")

plt.ylim(0, 100)

plt.grid(axis='y', linestyle='--', alpha=0.5)

# SAVE GRAPH
plt.savefig(
    "images/ranking_table.png",
    dpi=300,
    bbox_inches='tight'
)

# SHOW GRAPH
plt.show()

print("\nGraph Saved Successfully")