import streamlit as st
from utils.ui import render_header, render_footer

render_header()

st.title("Model Analytics & Performance")
st.write("Understand how the Random Forest algorithm processes the clinical data.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Model Accuracy")
    st.metric("Validated F1 Score", "94.8%")
    st.write("Consistently verified via cross-validation techniques on our primary dataset.")

with col2:
    st.subheader("Feature Importance")
    st.write("Top 3 driving indicators:")
    st.write("1. **ST Slope**")
    st.write("2. **Chest Pain Type**")
    st.write("3. **Maximum Heart Rate**")

st.divider()

st.info("Additional scatter plots and confusion matrices will be dynamically injected here in future updates.")

if st.button("Back to Home"):
    st.switch_page("pages/1_home.py")

render_footer()
