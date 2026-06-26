import streamlit as st
from utils.ui import render_header, render_footer
from utils.ml_pipeline import predict_heart_failure

render_header()

st.title("Patient Health Information")
st.write("Enter the clinical parameters below to generate a real-time predictive risk analysis.")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("Age", min_value=1, max_value=120, value=45)
        sex = st.selectbox("Sex", options=["M", "F"], format_func=lambda x: "Male" if x == "M" else "Female")
        cp = st.selectbox("Chest Pain Type", options=["ATA", "NAP", "ASY", "TA"])
        trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=50, max_value=250, value=120)
        chol = st.number_input("Cholesterol (mg/dl)", min_value=50, max_value=600, value=200)
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", options=["1", "0"], format_func=lambda x: "Yes" if x == "1" else "No")
    with col2:
        restecg = st.selectbox("Resting ECG", options=["Normal", "ST", "LVH"])
        thalach = st.number_input("Maximum Heart Rate (bpm)", min_value=60, max_value=220, value=150)
        exang = st.selectbox("Exercise-Induced Angina", options=["Y", "N"], format_func=lambda x: "Yes" if x == "Y" else "No")
        oldpeak = st.number_input("Oldpeak", min_value=-5.0, max_value=10.0, value=1.5, step=0.1)
        slope = st.selectbox("ST Slope", options=["Up", "Flat", "Down"])
        
    submitted = st.form_submit_button("Run Prediction Analysis", type="primary")

if submitted:
    # Validate required fields
    if None in [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope]:
        st.error("Please ensure all fields are filled before submitting.")
    else:
        # Construct dictionary with exact keys required by the ML pipeline
        data = {
            'Age': age,
            'Sex': sex,
            'ChestPainType': cp,
            'RestingBP': trestbps,
            'Cholesterol': chol,
            'FastingBS': fbs,
            'RestingECG': restecg,
            'MaxHR': thalach,
            'ExerciseAngina': exang,
            'Oldpeak': oldpeak,
            'ST_Slope': slope
        }
        
        try:
            results = predict_heart_failure(data)
            st.session_state.prediction_results = results
            st.switch_page("pages/3_results.py")
        except Exception as e:
            st.error(f"Error during prediction: {e}")

render_footer()
