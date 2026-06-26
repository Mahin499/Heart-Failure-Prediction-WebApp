import streamlit as st
import streamlit.components.v1 as components
import os
from utils.ml_pipeline import predict_heart_failure

st.set_page_config(page_title="HeartPredict AI", layout="wide", initial_sidebar_state="collapsed")

# Hide Streamlit's default UI elements to make it look like a pure web app
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            .block-container {
                padding-top: 0rem;
                padding-bottom: 0rem;
                padding-left: 0rem;
                padding-right: 0rem;
                max-width: 100%;
            }
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

# Initialize Session State
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'
if 'prediction_results' not in st.session_state:
    st.session_state.prediction_results = None

# Declare custom components
COMPONENTS_DIR = os.path.join(os.path.dirname(__file__), 'components')

# Only declare if directories exist (after build.py runs)
def get_component(name):
    path = os.path.join(COMPONENTS_DIR, name)
    if not os.path.exists(path):
        st.error(f"Component '{name}' not found. Please run 'python build.py'")
        st.stop()
    return components.declare_component(f"heartpredict_{name}", path=path)

def render_page(page_name):
    comp = get_component(page_name)
    
    # We pass session data to the component (useful for results page)
    # The component returns a dict when JS calls sendAction
    value = comp(data=st.session_state.prediction_results, key=page_name)
    
    if value:
        action = value.get("action")
        if action == "navigate":
            target = value.get("page", "home")
            # Only update and rerun if the page actually changed to prevent infinite loops
            if st.session_state.current_page != target:
                st.session_state.current_page = target
                st.rerun()
        elif action == "predict":
            data = value.get("data")
            if data:
                try:
                    # Run ML Model
                    results = predict_heart_failure(data)
                    st.session_state.prediction_results = results
                    st.session_state.current_page = 'results'
                    st.rerun()
                except FileNotFoundError as e:
                    st.error("Model Error: " + str(e))
                except ValueError as e:
                    st.error("Input Error: " + str(e))
                except Exception as e:
                    st.error("An unexpected error occurred during prediction: " + str(e))

# Router
if st.session_state.current_page == 'home':
    render_page('home')
elif st.session_state.current_page == 'predict':
    render_page('predict')
elif st.session_state.current_page == 'results':
    # Before rendering, we need to inject the prediction results into the HTML
    # But Streamlit custom components are static files. 
    # To modify the results dynamically, we will use a small hack: 
    # We will read the results index.html, inject the values, and use components.html
    # OR better, since we use `components.declare_component`, we can modify the index.html directly before rendering
    # or handle it via JS `event.data.args.data`.
    # Let's handle it by rewriting the index.html dynamically for Results page just before rendering.
    
    res = st.session_state.prediction_results
    if res:
        results_path = os.path.join(COMPONENTS_DIR, 'results', 'index.html')
        with open(results_path, 'r', encoding='utf-8') as f:
            html = f.read()
            
        # Replace placeholders natively in HTML
        # The design has "92%" for probability
        # Let's replace the large text
        import re
        html = re.sub(r'<span class="font-display-lg text-\[64px\] leading-none font-bold text-[^>]+>[0-9]+%</span>',
                      f'<span class="font-display-lg text-[64px] leading-none font-bold text-error">{int(res["probability"])}%</span>', html)
                      
        # Replace risk label "High Risk Detected"
        if res['risk_level'] == 'Low':
            html = html.replace('High Risk Detected', 'Low Risk Detected')
            html = html.replace('text-error', 'text-tertiary-fixed-variant')
            html = html.replace('bg-error-container', 'bg-tertiary-container')
        elif res['risk_level'] == 'Moderate':
            html = html.replace('High Risk Detected', 'Moderate Risk Detected')
            html = html.replace('text-error', 'text-orange-600')
            html = html.replace('bg-error-container', 'bg-orange-100')
            
        # Inject recommendations
        recs_html = ""
        for rec in res['recommendations']:
            recs_html += f'''
            <li class="flex items-start gap-sm bg-surface-container-low p-sm rounded-lg border border-outline-variant/30">
                <span class="material-symbols-outlined text-primary mt-xs">info</span>
                <div>
                    <span class="font-label-md text-label-md text-on-surface block">Recommendation</span>
                    <span class="font-body-md text-body-md text-on-surface-variant text-sm">{rec}</span>
                </div>
            </li>
            '''
            
        # Replace the ul content
        html = re.sub(r'<ul class="space-y-sm">.*?</ul>', f'<ul class="space-y-sm">{recs_html}</ul>', html, flags=re.DOTALL)
        
        with open(results_path, 'w', encoding='utf-8') as f:
            f.write(html)
            
    render_page('results')
    
elif st.session_state.current_page == 'analytics':
    render_page('analytics')
elif st.session_state.current_page == 'about':
    render_page('about')
else:
    render_page('home')
