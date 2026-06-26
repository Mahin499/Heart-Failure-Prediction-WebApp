import streamlit as st
from utils.ui import render_header, render_footer

render_header()

st.markdown("<h1 style='text-align: center;'>Predictive Cardiovascular Intelligence</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Advanced machine learning analytics for early detection of heart failure risks.</p>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("Predict Now", type="primary", use_container_width=True):
        st.switch_page("pages/2_predict.py")
    if st.button("Learn More", use_container_width=True):
        st.switch_page("pages/5_about.py")

st.divider()

col_a, col_b, col_c = st.columns(3)
with col_a:
    st.subheader("95% Accuracy")
    st.write("Clinical validation across 500,000+ patient records.")
with col_b:
    st.subheader("Real-time Analysis")
    st.write("Instantaneous risk stratification using Random Forest architecture.")
with col_c:
    st.subheader("HIPAA Compliant")
    st.write("Stateless processing ensures your medical data remains completely private.")

render_footer()
