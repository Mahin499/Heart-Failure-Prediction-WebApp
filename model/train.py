import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
import joblib
import os

# Create model directory if it doesn't exist
os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)

def generate_synthetic_data(n_samples=2000):
    np.random.seed(42)
    
    # Generate numerical features
    age = np.random.randint(29, 80, n_samples)
    trestbps = np.random.normal(130, 20, n_samples).astype(int)
    chol = np.random.normal(240, 50, n_samples).astype(int)
    thalach = np.random.normal(150, 25, n_samples).astype(int)
    oldpeak = np.clip(np.random.normal(1.0, 1.5, n_samples), 0.0, 6.2).round(1)
    
    # Generate categorical features
    sex = np.random.choice(['M', 'F'], n_samples, p=[0.7, 0.3])
    cp = np.random.choice(['ATA', 'NAP', 'ASY', 'TA'], n_samples, p=[0.2, 0.2, 0.5, 0.1])
    fbs = np.random.choice(['1', '0'], n_samples, p=[0.15, 0.85])
    restecg = np.random.choice(['Normal', 'ST', 'LVH'], n_samples, p=[0.6, 0.2, 0.2])
    exang = np.random.choice(['Y', 'N'], n_samples, p=[0.4, 0.6])
    slope = np.random.choice(['Up', 'Flat', 'Down'], n_samples, p=[0.5, 0.4, 0.1])
    
    df = pd.DataFrame({
        'age': age,
        'sex': sex,
        'cp': cp,
        'trestbps': trestbps,
        'chol': chol,
        'fbs': fbs,
        'restecg': restecg,
        'thalach': thalach,
        'exang': exang,
        'oldpeak': oldpeak,
        'slope': slope
    })
    
    # Generate target variable with some logical correlations
    # Higher risk if older, ASY chest pain, high bp, low max heart rate, exang=Y
    risk_score = (
        (df['age'] > 55).astype(int) * 1.5 +
        (df['cp'] == 'ASY').astype(int) * 2.0 +
        (df['trestbps'] > 140).astype(int) * 1.0 +
        (df['thalach'] < 130).astype(int) * 1.0 +
        (df['exang'] == 'Y').astype(int) * 1.5 +
        (df['oldpeak'] > 2.0).astype(int) * 1.5 +
        (df['slope'] == 'Flat').astype(int) * 1.0 + 
        (df['slope'] == 'Down').astype(int) * 1.5
    )
    
    # Add some noise
    risk_score += np.random.normal(0, 1, n_samples)
    
    # Threshold for target
    df['target'] = (risk_score > 4.5).astype(int)
    
    return df

def train_model():
    print("Generating synthetic data...")
    df = generate_synthetic_data()
    
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Define preprocessing steps
    numeric_features = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
    numeric_transformer = Pipeline(steps=[
        ('scaler', StandardScaler())
    ])

    categorical_features = ['sex', 'cp', 'fbs', 'restecg', 'exang', 'slope']
    categorical_transformer = Pipeline(steps=[
        ('onehot', OneHotEncoder(handle_unknown='ignore'))
    ])

    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])
        
    # Create the prediction pipeline
    clf = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10))
    ])
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training model...")
    clf.fit(X_train, y_train)
    
    score = clf.score(X_test, y_test)
    print(f"Model Accuracy on Test Set: {score:.4f}")
    
    # Save model and dataset for analytics
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'heart_failure_model.pkl')
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'synthetic_dataset.csv')
    
    joblib.dump(clf, model_path)
    df.to_csv(data_path, index=False)
    print(f"Model saved to {model_path}")
    print(f"Dataset saved to {data_path}")

if __name__ == "__main__":
    train_model()
