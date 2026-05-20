import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.parser import extract_text_from_pdf
from utils.cleaner import clean_text
from utils.matcher import (
    calculate_similarity,
    extract_skills,
    missing_skills
)

st.set_page_config(
    page_title="ATS Resume Screener",
    layout="wide"
)

# ADD BEAUTIFUL UI HERE

st.markdown(
    """
    <h1 style='text-align:center;color:#4CAF50;'>
    AI ATS Resume Screener
    </h1>
    """,
    unsafe_allow_html=True
)

st.sidebar.title("About")

st.sidebar.info(
    "This project uses NLP and Machine Learning "
    "to analyze resumes."
)

# MAIN APP STARTS HERE

st.write("Upload your resume and compare it with a job description.")

job_description = st.text_area(
    "Paste Job Description",
    height=250
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)