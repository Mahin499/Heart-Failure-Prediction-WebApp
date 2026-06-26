import streamlit as st
from utils.ui import render_header, render_footer

render_header()

st.title("Terms & Conditions")
st.write("Governing rules and disclaimers for the HeartPredict AI service.")

st.subheader("Acceptable Use")
st.write("By accessing this platform, you agree to input accurate clinical metrics to the best of your knowledge. Abuse, reverse engineering of the AI model, or unauthorized data scraping is strictly prohibited.")

st.subheader("Medical Disclaimer")
st.write("HeartPredict AI is a computational tool. It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of a qualified health provider with any questions you may have regarding a medical condition.")

st.subheader("Prediction Disclaimer")
st.write("While our Random Forest model operates at an approximate 95% accuracy on our validation dataset, false positives and false negatives can occur. The AI is a supportive diagnostic mechanism.")

st.subheader("User Responsibilities")
st.write("Users are solely responsible for actions taken based on the predictions. In the event of a high-risk prediction, you are urged to immediately consult medical professionals.")

st.subheader("Liability")
st.write("The developers and affiliates of HeartPredict AI shall not be held liable for any damages, health consequences, or misdiagnoses arising from the use or inability to use this platform.")

render_footer()
