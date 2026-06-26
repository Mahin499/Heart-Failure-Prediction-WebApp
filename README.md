# Heart Failure Prediction WebApp

![Heart Failure Prediction Banner](assets/banner.png)

## Project Overview
The Heart Failure Prediction WebApp is a modern, high-fidelity application that leverages machine learning to predict a patient's risk of heart disease based on clinical parameters. Built entirely on a Native Streamlit Multipage architecture, it delivers a robust Random Forest model through an intuitive and structurally sound UI/UX design.

## Features
- **Native Streamlit Multipage Architecture**: Utilizes Streamlit's `st.navigation` and `pages/` directory structure for seamless, robust page transitions (Home, Predict, Results, Analytics, About, Privacy, Terms, Contact).
- **Machine Learning**: Predicts cardiovascular risk using an optimized `scikit-learn` Random Forest Classifier (`heart_failure_model.pkl`).
- **Dynamic Analysis**: Automatically calculates predictive probabilities and generates personalized clinical recommendations on the Results dashboard.
- **Client-Side Validation**: Ensures rigorous input validation before predictions are dispatched to the server.

## Installation & How to Run on Your Device

### Prerequisites
- Python 3.8+
- Git

### Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/Mahin499/Heart-Failure-Prediction-WebApp.git
   cd Heart-Failure-Prediction-WebApp
   ```
2. **Create and activate a virtual environment (Recommended)**:
   - On **Windows**:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
To run the application locally on your device, execute the following command:
```bash
python -m streamlit run app.py
```
This will launch the app in your default web browser at `http://localhost:8501`. 
Navigate through the application to read about the model, enter patient metrics on the prediction page, and instantly receive risk assessments!

## Model Information
- **Algorithm**: Random Forest Classifier
- **Features Used**: Age, Sex, Chest Pain Type, Resting BP, Cholesterol, Fasting Blood Sugar, Resting ECG, Maximum Heart Rate, Exercise Angina, ST Slope, and Oldpeak.
- **Preprocessing**: Robust scaling applied identically to the underlying training dataset for maximum precision. Categorical attributes undergo direct ordinal mapping matching the `pandas` `.cat.codes` standard.

## Folder Structure
```text
Heart-Failure-Prediction-WebApp/
├── assets/                 # Images and icons used in the UI
├── docs/                   # Product documentation (PRD, Architecture, Problem Statement)
├── model/                  # Training scripts and artifacts
├── pages/                  # Streamlit Native Multipage Python Scripts (1_home.py, 2_predict.py, etc.)
├── utils/                  # Backend ML prediction pipeline and UI shared components
├── app.py                  # Main Streamlit application router and logic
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
