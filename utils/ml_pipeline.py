import os
import joblib
import numpy as np
import streamlit as st

@st.cache_resource
def load_model():
    """Load the trained Random Forest model from disk."""
    model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'heart_failure_model.pkl')
    if not os.path.exists(model_path):
        raise FileNotFoundError("The model file 'heart_failure_model.pkl' could not be found.")
    return joblib.load(model_path)

def predict_heart_failure(input_data):
    """
    Preprocess input and generate heart failure prediction.
    Expected keys: Age, Sex, ChestPainType, RestingBP, Cholesterol, FastingBS, RestingECG, MaxHR, ExerciseAngina, Oldpeak, ST_Slope
    """
    model = load_model()
    
    # 1. Feature Mapping & Categorical Encoding
    # Match the `.astype("category").cat.codes` mapping from the notebook exactly
    sex_map = {'F': 0, 'M': 1}
    cpt_map = {'ASY': 0, 'ATA': 1, 'NAP': 2, 'TA': 3}
    ecg_map = {'LVH': 0, 'Normal': 1, 'ST': 2}
    angina_map = {'N': 0, 'Y': 1}
    slope_map = {'Down': 0, 'Flat': 1, 'Up': 2}

    try:
        features = [
            float(input_data['Age']),
            sex_map[input_data['Sex']],
            cpt_map[input_data['ChestPainType']],
            float(input_data['RestingBP']),
            float(input_data['Cholesterol']),
            float(input_data['FastingBS']),
            ecg_map[input_data['RestingECG']],
            float(input_data['MaxHR']),
            angina_map[input_data['ExerciseAngina']],
            float(input_data['Oldpeak']),
            slope_map[input_data['ST_Slope']]
        ]
    except KeyError as e:
        raise ValueError(f"Missing or invalid input field: {e}")

    # 2. Feature Scaling
    # The notebook applied StandardScaler() across ALL features before fitting the model.
    # Since the scaler wasn't saved, we reconstruct the transformation using the dataset's parameters.
    # Numerical features from notebook `df.describe()`:
    # Categorical features derived manually from dataset frequencies.
    means = np.array([
        53.510893,  # Age
        0.78976,    # Sex
        0.78104,    # ChestPainType
        132.396514, # RestingBP
        198.799564, # Cholesterol
        0.233115,   # FastingBS
        0.989,      # RestingECG
        136.809368, # MaxHR
        0.404,      # ExerciseAngina
        0.887364,   # Oldpeak
        1.361       # ST_Slope
    ])
    
    stds = np.array([
        9.432617,   # Age
        0.40747,    # Sex
        0.956,      # ChestPainType
        18.514154,  # RestingBP
        109.384145, # Cholesterol
        0.423046,   # FastingBS
        0.634,      # RestingECG
        25.460334,  # MaxHR
        0.490,      # ExerciseAngina
        1.066570,   # Oldpeak
        0.606       # ST_Slope
    ])
    
    scaled_features = (np.array(features) - means) / stds
    X_input = scaled_features.reshape(1, -1)

    # 3. Prediction
    # The joblib model is a single RandomForestClassifier
    prediction = model.predict(X_input)[0]
    prob = model.predict_proba(X_input)[0]
    
    confidence = float(np.max(prob))
    risk_level = "High" if prediction == 1 else "Low"
    
    recommendations = []
    if risk_level == "High":
        recommendations = [
            "Schedule an immediate consultation with a cardiologist.",
            "Monitor blood pressure and cholesterol levels daily.",
            "Avoid strenuous physical activities until medical clearance."
        ]
    else:
        if features[3] > 130 or features[4] > 200:
            recommendations.append("Consider dietary changes to manage BP/Cholesterol.")
        recommendations.append("Maintain a healthy lifestyle with regular cardiovascular exercise.")
        recommendations.append("Continue routine annual medical check-ups.")

    return {
        'prediction': int(prediction),
        'probability': confidence * 100,
        'risk_level': risk_level,
        'recommendations': recommendations
    }
