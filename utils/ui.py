import streamlit as st

def render_header():
    st.markdown("""
        <style>
        .header-title {
            color: #1f6feb;
            font-size: 24px;
            font-weight: 600;
        }
        .header-link {
            color: #1f6feb;
            text-decoration: none;
            font-weight: 500;
            float: right;
            padding-top: 5px;
        }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        st.markdown('<span class="header-title">💙 HeartPredict AI</span>', unsafe_allow_html=True)
    with col2:
        st.markdown('<a href="https://github.com/Mahin499/Heart-Failure-Prediction-WebApp" target="_blank" class="header-link">GitHub</a>', unsafe_allow_html=True)
    st.divider()

def render_footer():
    st.divider()
    
    col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1])
    
    with col1:
        st.markdown("© 2024 HeartPredict AI.")
    with col2:
        if st.button("Privacy Policy", key="btn_privacy", use_container_width=True):
            st.switch_page("pages/6_privacy.py")
    with col3:
        if st.button("Terms & Conditions", key="btn_terms", use_container_width=True):
            st.switch_page("pages/7_terms.py")
    with col4:
        if st.button("Contact Support", key="btn_contact", use_container_width=True):
            st.switch_page("pages/8_contact.py")
    with col5:
        st.markdown('[LinkedIn](https://linkedin.com)')
