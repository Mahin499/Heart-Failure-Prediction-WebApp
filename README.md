# Heart Failure Prediction WebApp

![Heart Failure Prediction Banner](assets/banner.png)

## Project Overview
The Heart Failure Prediction WebApp is a modern, high-fidelity application that leverages machine learning to predict a patient's risk of heart disease based on clinical parameters. Built entirely on a custom-designed Streamlit architecture, it delivers a robust Random Forest model through an exact replica of the Stitch AI UI/UX design.

## Features
- **100% Design Fidelity**: Utilizes Streamlit Custom Components (Vanilla HTML/JS) to preserve the exact Tailwind styling from Stitch AI.
- **Machine Learning**: Predicts cardiovascular risk using an optimized `scikit-learn` Random Forest Classifier.
- **Dynamic Analysis**: Automatically injects predictive probabilities and generates personalized clinical recommendations on the Results dashboard.
- **Single Page Application Experience**: Native Streamlit elements are hidden to provide a seamless, modern web app flow.
- **Client-Side Validation**: Ensures rigorous input validation before predictions are dispatched to the server.

## Screenshots
*(Add screenshots of the Home, Predict, and Results pages here)*

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/Mahin499/Heart-Failure-Prediction-WebApp.git
   cd Heart-Failure-Prediction-WebApp
   ```
2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .\.venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the application using Streamlit:
```bash
streamlit run app.py
```
This will launch the app on `http://localhost:8501`. Navigate through the application to read about the model, enter patient metrics, and instantly receive risk assessments.

## Model Information
- **Algorithm**: Random Forest Classifier
- **Features Used**: Age, Sex, Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, Resting ECG, Maximum Heart Rate, Exercise Angina, ST Slope, and Oldpeak.
- **Preprocessing**: Robust scaling applied identically to the underlying training dataset for maximum precision. Categorical attributes undergo direct ordinal mapping matching the `pandas` `.cat.codes` standard.

## Folder Structure
```
Heart-Failure-Prediction-WebApp/
│
├── .streamlit/             # Streamlit specific configurations (if any)
├── assets/                 # Images and icons used in the UI
├── components/             # Streamlit Custom Components (compiled Vanilla HTML/JS)
├── docs/                   # Product documentation (PRD, Architecture, Problem Statement)
├── model/                  # Training scripts and artifacts
├── stitch_heartpredict_ai_dashboard/ # Source Stitch AI HTML exports
├── utils/                  # Backend ML prediction pipeline script
├── app.py                  # Main Streamlit application router and logic
├── build.py                # Build script for parsing HTML into components
├── heart_failure_model.pkl # Trained Random Forest Model
├── requirements.txt        # Python dependencies
└── README.md
```

## Deployment
This application is fully optimized for **Streamlit Community Cloud**:
1. Commit and push the repository to GitHub.
2. Sign in to [share.streamlit.io](https://share.streamlit.io/).
3. Deploy the application pointing to `app.py`.
4. No additional runtime configuration is required as all dependencies are dynamically resolved via `requirements.txt`.

## License
MIT License. See `LICENSE` for more information.

## Future Improvements
- **Model Retraining Pipeline**: Add endpoints for doctors to submit ground-truth corrections.
- **Extended Visualizations**: Plotting dynamic confidence intervals in the analytics page.
- **Cloud Database Integration**: Securely log anonymized inference requests for performance monitoring.
