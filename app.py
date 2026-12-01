import streamlit as st
import pandas as pd
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("AI-Based Student Performance Predictor")

st.write("Predict student performance using Machine Learning.")

study_hours = st.number_input("Study Hours per Day", min_value=0, max_value=12)
attendance = st.number_input("Attendance Percentage", min_value=0, max_value=100)
assignments = st.number_input("Assignment Completion (%)", min_value=0, max_value=100)
previous_score = st.number_input("Previous Exam Score", min_value=0, max_value=100)

if st.button("Predict Performance"):

    input_data = pd.DataFrame(
        [[study_hours, attendance, assignments, previous_score]],
        columns=[
            "Study_Hours",
            "Attendance",
            "Assignments",
            "Previous_Score"
        ]
    )

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Prediction: Good Performance")
    else:
        st.warning("Prediction: Needs Improvement")
