import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Resume Screening Dashboard",
    layout="wide"
)

st.title("Automated Resume Screening Dashboard")

try:

    df = pd.read_csv(
        "outputs/resume_screening_results.csv"
    )

    st.subheader("Resume Screening Results")

    st.dataframe(df)

    st.subheader("Shortlisted Candidates")

    shortlisted = df[
        df["Status"] == "Shortlisted"
    ]

    st.dataframe(shortlisted)

    st.success("Dashboard Loaded Successfully")

except:

    st.error("Run main.py first")