import streamlit as st

st.set_page_config(layout="wide", initial_sidebar_state="collapsed", page_title="HeartPredict AI")

pages = {
    "Application": [
        st.Page("pages/1_home.py", title="Home", url_path="home", default=True),
        st.Page("pages/2_predict.py", title="Predict", url_path="predict"),
        st.Page("pages/3_results.py", title="Results", url_path="results"),
        st.Page("pages/4_analytics.py", title="Analytics", url_path="analytics"),
    ],
    "Information": [
        st.Page("pages/5_about.py", title="About", url_path="about"),
        st.Page("pages/6_privacy.py", title="Privacy Policy", url_path="privacy"),
        st.Page("pages/7_terms.py", title="Terms & Conditions", url_path="terms"),
        st.Page("pages/8_contact.py", title="Contact", url_path="contact"),
    ]
}

pg = st.navigation(pages, position="hidden")
pg.run()
