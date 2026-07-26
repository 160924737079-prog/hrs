import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="Study Hours Prediction",
    page_icon="📚",
    layout="wide"
)

MODEL = "study_hours_prediction.pkl"

if not os.path.exists(MODEL):
    st.error("Model file not found.")
    st.stop()

model = joblib.load(MODEL)

st.title("📚 Study Hours Prediction")

st.write("Enter the student details below.")

col1, col2 = st.columns(2)

with col1:
    exam_score = st.number_input(
        "Exam Score",
        min_value=0.0,
        max_value=100.0,
        value=80.0
    )

    previous_scores = st.number_input(
        "Previous Scores",
        min_value=0.0,
        max_value=100.0,
        value=75.0
    )

with col2:
    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=90.0
    )

    tutoring_sessions = st.number_input(
        "Tutoring Sessions",
        min_value=0.0,
        max_value=20.0,
        value=2.0
    )

if st.button("Predict Study Hours", use_container_width=True):

    input_data = pd.DataFrame({
        "Exam_Score": [exam_score],
        "Previous_Scores": [previous_scores],
        "Attendance": [attendance],
        "Tutoring_Sessions": [tutoring_sessions]
    })

    prediction = model.predict(input_data)[0]

    st.success(
        f"📚 Required Study Hours: **{prediction:.2f} Hours**"
    )