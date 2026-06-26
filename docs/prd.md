# Product Requirements Document (PRD): HeartPredict AI

## Executive Summary
HeartPredict AI is a predictive healthcare web application built using Streamlit and Python. It employs a Random Forest machine learning model to evaluate an individual's risk of heart failure based on essential clinical parameters. The application strictly adheres to the provided Stitch AI design system, ensuring a premium, user-friendly, and accessible experience for all users.

## Product Vision
To democratize preliminary cardiovascular risk assessment by providing an intuitive, highly accurate, and visually engaging tool that empowers patients to understand their health metrics and assists researchers in analyzing population health trends.

## Goals
- **Primary**: Deliver a fully functional heart failure prediction application that matches the provided UI design flawlessly.
- **Secondary**: Ensure robust, accurate model predictions and real-time responsiveness.
- **Tertiary**: Create a modular and maintainable codebase that allows for future enhancements (e.g., doctor portals, real-time EHR integration).

## Project Scope
This PRD covers the development of the frontend interface (using Streamlit Custom Components for perfect visual fidelity), the backend logic for routing and data processing, and the integration of a Random Forest classification model. It includes 5 core pages: Home, Predict, Results, Analytics, and About. 

## Features
- Interactive patient input form with 11 distinct clinical parameters.
- Real-time form validation preventing incomplete or invalid data submission.
- Integration with a pre-trained scikit-learn Random Forest model (`heart_failure_model.pkl`).
- Dynamic Results Dashboard presenting risk scores, probabilities, and personalized recommendations.
- Interactive Analytics Dashboard visualizing model performance and feature correlations.
- Seamless, single-page-application-like routing implemented within the Streamlit ecosystem.

## User Roles
### Patient
- Can access the landing page to learn about the application.
- Can input personal clinical data into the prediction form.
- Can view their personalized risk assessment and lifestyle recommendations.
### Doctor (future)
- Will have authenticated access to review patient submissions.
- Can override predictions or add clinical notes.
### Researcher
- Can access the Analytics dashboard to view model accuracy, confusion matrices, and feature importance.
- Can analyze synthetic/anonymized dataset distributions.

## Prediction Workflow
1. User navigates to the Predict page.
2. User inputs 11 required clinical features.
3. User clicks "Run Prediction Analysis".
4. Frontend validates data. If valid, data is sent to the Python backend.
5. Python backend scales/encodes data and invokes the Random Forest model.
6. Model returns prediction class (0 or 1) and probability.
7. Backend routes the user to the Results page, injecting the prediction data dynamically.
8. User views Risk Badge, Probability, and Recommendations.

## Navigation Flow
- **Landing Page**: Entry point. Contains a hero section and a call-to-action (CTA) to the Predict page.
- **Predict Page**: The core clinical input form.
- **Results Page**: Displayed only after a successful prediction. Shows risk analysis.
- **Analytics Dashboard**: Accessible via the top navigation/footer. Displays data visualizations.
- **About Page**: Accessible via navigation. Details clinical validation and terms.

## All Components
- **Buttons**: Primary CTA, Secondary outlines, GitHub/Social links. All must maintain hover, active, and focus states as per the design.
- **Cards**: Glassmorphism cards for forms and results.
- **Forms**: Input fields, select dropdowns, with strict focus rings (input-glow).
- **Charts**: Visualizations in the Analytics page (Confusion Matrix, Feature Importance, Scatter Plots).
- **Icons**: Material Symbols Outlined used across navigation and form labels.
- **Recommendation Cards**: Actionable advice dynamically generated on the Results page.
- **Prediction Badge**: High/Low risk badges dynamically colored.
- **Loading States**: Minimal Streamlit loading indicators during model inference.

## Validation
- **Required Fields**: All 11 parameters are mandatory.
- **Numerical Ranges**: 
  - Age: 1-120
  - Resting BP: 50-250 mm Hg
  - Cholesterol: 100-600 mg/dl
  - Max Heart Rate: 60-220 bpm
  - Oldpeak: -5.0 to 10.0
- **Empty Submissions**: Prevented by JavaScript prior to backend processing.

## UI/UX Standards
- **Animations**: CSS transitions on button hovers, input focus, and page loads.
- **Responsiveness**: Tailwind container-queries and flexbox grids ensure adaptability across mobile, tablet, and desktop viewports.
- **Accessibility**: High contrast text, semantic HTML, and ARIA labels where applicable.
- **Color Palette**: Based on the Stitch AI Tailwind config (Primary: `#0056c3`, Background: `#f8f9ff`, Error: `#ba1a1a`, etc.).
- **Typography**: `Inter` font family for all text elements.
- **Spacing**: Follows strict design tokens (`md: 24px`, `lg: 48px`, etc.).

## User Stories
1. **As a Patient**, I want to input my clinical data easily so that I can understand my risk of heart failure.
2. **As a Patient**, I want clear, friendly error messages if I forget a field so that I can correct it immediately.
3. **As a Patient**, I want to see a clear risk badge and actionable recommendations based on my results.
4. **As a Researcher**, I want to view the model's feature importance so that I can understand which clinical factors drive the predictions most.

## Acceptance Criteria
- [ ] The Streamlit application launches without terminal errors.
- [ ] The UI perfectly matches the Stitch AI HTML/CSS exports on all viewports.
- [ ] Every button and navigation link correctly transitions the user to the expected view.
- [ ] The prediction form successfully captures data, passes it to the ML model, and renders the correct result.
- [ ] Form validation prevents invalid requests.
- [ ] The model file `heart_failure_model.pkl` is loaded seamlessly.

## Future Enhancements
- Integration with FHIR / Electronic Health Records.
- User authentication and historical tracking of predictions.
- PDF export functionality for results.

## Deployment
- The application will be structured to be easily deployed on platforms like Streamlit Community Cloud, Heroku, or AWS EC2.
- A `requirements.txt` file will specify all necessary dependencies (Streamlit, scikit-learn, pandas, numpy).

## Testing
- Unit tests for the ML pipeline (ensuring consistent preprocessing).
- Manual UI testing against the Stitch AI designs.
- End-to-end integration testing of the prediction workflow.
