import streamlit as st
from utils.ui import render_header, render_footer

render_header()

st.title("Contact & Developer Information")
st.write("Reach out for support, inquiries, or clinical validation feedback.")

st.subheader("Developer Name")
st.write("Mahin")

st.subheader("GitHub")
st.write("[Mahin499/Heart-Failure-Prediction-WebApp](https://github.com/Mahin499/Heart-Failure-Prediction-WebApp)")

st.subheader("LinkedIn")
st.write("[LinkedIn Profile](https://linkedin.com)")

st.subheader("Email")
st.write("support@heartpredict.example.com")

st.subheader("Project Repository")
st.write("The complete Streamlit web application, including the Random Forest Machine Learning pipeline, is documented and maintained in the primary GitHub repository.")

render_footer()
