import streamlit as st
from utils.ui import render_header, render_footer

render_header()

if 'prediction_results' not in st.session_state:
    st.warning("No prediction data found. Please run a prediction first.")
    if st.button("Go to Predict Page"):
        st.switch_page("pages/2_predict.py")
else:
    res = st.session_state.prediction_results
    
    st.title("Prediction Results")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.metric("Risk Probability", f"{int(res['probability'])}%")
        
        if res['risk_level'] == 'Low':
            st.success("Low Risk Detected")
        elif res['risk_level'] == 'Moderate':
            st.warning("Moderate Risk Detected")
        else:
            st.error("High Risk Detected")
            
    with col2:
        st.subheader("Clinical Recommendations")
        for rec in res['recommendations']:
            st.info(rec)
            
    st.divider()
    
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("Recalculate Risk", use_container_width=True):
            st.switch_page("pages/2_predict.py")
    with col_b:
        if st.button("View Analytics", type="primary", use_container_width=True):
            st.switch_page("pages/4_analytics.py")

render_footer()
