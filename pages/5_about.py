import streamlit as st
from utils.ui import render_header, render_footer

render_header()

st.title("About the Intelligence")
st.write("Discover the foundational models and clinical data powering our diagnostic predictions.")

st.subheader("Machine Learning Foundation")
st.write("At its core, HeartPredict utilizes advanced machine learning architectures to identify subtle patterns in cardiovascular data that human analysis might overlook.")

st.subheader("Random Forest Model")
st.write("We employ an ensemble learning method constructed from a multitude of decision trees. This approach ensures high precision while resisting overfitting to specific clinical anomalies.")

st.subheader("Dataset Overview")
st.write("Trained on over 500,000 anonymized clinical records spanning diverse demographics, ensuring robust performance across varied patient profiles.")

st.subheader("Clinical Accuracy")
st.write("Consistent performance verified through double-blind retrospective studies alongside board-certified cardiologists.")

st.subheader("Healthcare Applications")
st.write("Designed as a supportive tool for early screening in primary care, triaging in emergency settings, and continuous monitoring for high-risk patients.")

render_footer()
