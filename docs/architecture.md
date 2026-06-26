# Architecture Document: HeartPredict AI

## High-Level Architecture
The HeartPredict AI system follows a decoupled, modular architecture within the Streamlit ecosystem. To ensure 100% visual fidelity with the provided Stitch AI templates, the frontend relies on Streamlit Custom Components (Vanilla HTML/JS) to render the UI, while the backend utilizes Streamlit's Python event loop to manage state, routing, and machine learning inference.

## Frontend
- **Technology**: Streamlit Custom Components, HTML5, Tailwind CSS, Vanilla JavaScript.
- **Responsibility**: Rendering the exact UI from the design files, handling user input, performing client-side form validation, and passing data back to the Streamlit Python backend.
- **Implementation**: Each major view (Home, Predict, Results, Analytics, About) is encapsulated as a standalone Streamlit Custom Component (`components.declare_component`). JavaScript within these components communicates with Python via `Streamlit.setComponentValue()`.

## Backend
- **Technology**: Python 3, Streamlit.
- **Responsibility**: State management (`st.session_state`), routing between pages based on frontend events, invoking the ML pipeline, and serving the custom components.
- **Implementation**: `app.py` acts as the main controller. It listens for state changes from the custom components (e.g., `action: navigate` or `action: predict`) and conditionally renders the appropriate component.

## Machine Learning Model
- **Technology**: `scikit-learn`, `pandas`, `numpy`, `joblib`.
- **Model Type**: Random Forest Classifier.
- **Artifact**: `heart_failure_model.pkl` (a serialized pipeline containing both data preprocessors and the trained classifier).

## Prediction Pipeline
1. **Input**: Dictionary of 11 raw clinical features from the frontend.
2. **Preprocessing**: The `ml_pipeline.py` script formats the data into a Pandas DataFrame. The pipeline applies standard scaling to numerical features and encoding to categorical features.
3. **Inference**: The preprocessed data is passed to the `predict_proba` method of the Random Forest model.
4. **Output**: The model returns the probability of heart failure (Class 1) and the predicted class.
5. **Post-processing**: The backend generates a Risk Level (Low/High) and contextual medical recommendations based on the probability score, which are then passed back to the Results component.

## Data Flow
1. **User Input** → *Streamlit Component (HTML/JS)*
2. **Client Validation** (Pass/Fail)
3. **Valid Data** → *Streamlit Python Backend* (via `Streamlit.setComponentValue`)
4. **Python Backend** → *ML Pipeline* (`utils/ml_pipeline.py`)
5. **ML Pipeline** → *Random Forest Model* (`model/heart_failure_model.pkl`)
6. **Prediction Result** → *Python Backend*
7. **Python Backend** updates `st.session_state` and renders *Results Component*
8. **Results Component** displays data to the user.

## Folder Structure
```text
Heart-Failure-Prediction-WebApp/
├── assets/                  # Images, SVGs, and other static files
├── components/              # Streamlit Custom Components (HTML/JS/CSS)
│   ├── home/
│   ├── about/
│   ├── predict/
│   ├── results/
│   └── analytics/
├── docs/                    # Documentation (PRD, Architecture, Problem Statement)
├── model/                   # ML Model and training scripts
│   ├── train.py             # Script to generate synthetic data and train model
│   └── heart_failure_model.pkl # Serialized model
├── pages/                   # (Optional) Native Streamlit multipage routing (if used)
├── utils/                   # Helper functions
│   └── ml_pipeline.py       # Wrapper for model loading and inference
├── styles/                  # Global CSS variables (if necessary)
├── app.py                   # Main Streamlit application entry point
└── requirements.txt         # Python dependencies
```

## Component Architecture
Each folder in `components/` contains an `index.html` file that perfectly mirrors the Stitch AI design.
A small `<script>` block is injected to load `streamlit-component-lib` and manage bidirectional communication:
- `onRender`: Triggered by Python to pass initial data (e.g., passing prediction results into the Results page).
- `sendValue`: Triggered by JS to pass data to Python (e.g., form submissions or navigation requests).

## Model Loading
The model is loaded using `joblib.load()` and cached in memory using Streamlit's `@st.cache_resource` decorator to prevent reloading the model on every interaction, ensuring sub-second inference times.

## Prediction Process
The system is stateless. Patient data is held in memory during the session lifecycle (`st.session_state`) and is discarded once the session ends or the app is closed.

## Error Handling
- **Frontend**: Empty fields and out-of-bounds numbers trigger native HTML5 validation and custom JS alerts/error states preventing submission.
- **Backend**: `try-except` blocks wrap the ML pipeline. If an inference error occurs, the user is safely routed to a generic error state or the Predict page is refreshed with a warning message, preventing app crashes.

## State Management
Streamlit's native `st.session_state` is the single source of truth.
Key state variables:
- `current_page`: Tracks the active view (home, predict, results, analytics, about).
- `prediction_results`: Stores the latest inference output (probability, risk level, recommendations) to be passed to the Results component.

## Future API Design
If decoupled further, the ML pipeline can be moved to a standalone FastAPI microservice, exposing a `/predict` POST endpoint. The Streamlit backend would then function purely as an API consumer.

## Deployment Architecture
The application is designed for containerized deployment (Docker) or direct hosting on Streamlit Community Cloud.
- **Environment**: Python 3.9+
- **Execution**: `streamlit run app.py`

## Security
- Input sanitization on both frontend (JS) and backend (Pandas type casting).
- No cross-site scripting (XSS) vulnerabilities due to controlled HTML execution within Streamlit Custom Component iframes.
- No database connections, preventing SQL injection risks.

## Performance
- **Caching**: Heavy operations (model loading) are cached via `@st.cache_resource`.
- **Inference**: Random Forest inference on a single row is highly performant (O(log N) depth), resulting in sub-millisecond execution times. Total round-trip time is dominated by network latency, well within the <2s requirement.
