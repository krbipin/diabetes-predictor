#🩺 SwasthyaAI: Diabetes Risk Predictor

###A society-welfare AI tool to check early risks of diabetes — powered by Machine Learning.


##📌 Project Overview

SwasthyaAI is an interactive web application that uses Machine Learning to predict the risk of diabetes based on a user's health parameters. This tool is built for social welfare, enabling people to understand their diabetes risk at an early stage and seek medical attention in time.
The project uses an ML model trained on the Pima Indians Diabetes Dataset, which performs binary classification on 8 health features — predicting Diabetic (1) or Non-Diabetic (0).


##✨ Features

🖥️ Interactive Web UI — Streamlit-powered clean interface with a two-column layout
🤖 Pre-trained ML Model — Trained model saved in .sav format using pickle
⚖️ Feature Scaling — Input data is normalized via StandardScaler before prediction
⚠️ Risk Alert System — High Risk or Low Risk result is clearly displayed to the user
🏥 Medical Disclaimer — Tool is for awareness only and does not replace professional advice
☁️ GitHub Codespaces Ready — .devcontainer configuration included for instant cloud setup

##🗂️ Project Structure

diabetes-predictor/
│
├── .devcontainer/
│   └── devcontainer.json       # GitHub Codespaces configuration
│
├── app.py                      # Main Streamlit application
├── diabetes_model.sav          # Trained ML model (pickle format)
├── scaler.sav                  # Fitted StandardScaler (pickle format)
└── requirements.txt            # Python dependencies

##🧠 How It Works

###Input Features

The app collects 8 health parameters from the user:
Feature                          Description                                  Range
Pregnancies                      Number of pregnancies (0 for males)          0 – 20
Glucose Level                    Plasma glucose concentration                 0 – 300
Blood Pressure                   Diastolic blood pressure (mm Hg)             0 – 200
Skin Thickness                   Triceps skin fold thickness (mm)             0 – 100
Insulin Level                    2-Hour serum insulin (mu U/ml)               0 – 900
BMI                              Body Mass Index                              0.0 – 70.0
Diabetes Pedigree Function       Genetic risk score based on family history   0.000 – 3.000
Age                              Age in years                                 1 – 120

###Prediction Pipeline

User Input (8 values)
        ↓
NumPy Array [1 × 8]
        ↓
StandardScaler.transform()   ← scaler.sav
        ↓
Model.predict()              ← diabetes_model.sav
        ↓
Output: 0 (Low Risk) or 1 (High Risk)

##🚀 Getting Started
###Prerequisites
Python 3.11+
pip package manager

###1. Clone the Repository
git clone https://github.com/krbipin/diabetes-predictor.git
cd diabetes-predictor

###2. Install Dependencies
pip install -r requirements.txt

###3. Run the App
streamlit run app.py
Opens in your browser at: http://localhost:8501

##☁️ Run on GitHub Codespaces
This project is fully configured for GitHub Codespaces:

Open the repository on GitHub
Click "Code" → "Codespaces" → "Create codespace on main"
The environment will set up automatically and the Streamlit app will start on port 8501
A browser preview will open automatically

##📦 Dependencies
streamlit          # Web application framework
pandas             # Data manipulation
numpy              # Numerical computations
scikit-learn==1.7.2  # Machine learning (model + scaler)

##📊 Model Details
Property                 Details
Dataset                  Pima Indians Diabetes Dataset
Task                     Binary Classification
Output Classes           0 = Non-Diabetic, 1 = Diabetic
Preprocessing            StandardScaler (feature normalization)
Model Format             Python pickle (.sav)
Framework                scikit-learn


##🖼️ App UI Layout

###Two-column input form:
Left column: Pregnancies, Glucose, Blood Pressure, Skin Thickness
Right column: Insulin, BMI, Diabetes Pedigree Function, Age
"Predict Risk Status" button → displays result


###Result Messages:
🔴 ⚠️ High Risk — Indicates a high probability of diabetes; consult a doctor immediately
🟢 ✅ Low Risk — Low risk detected; maintain a healthy lifestyle

##⚠️ Disclaimer

This tool is for educational and social awareness purposes only.
It is not a substitute for professional medical advice, diagnosis, or treatment.
Always consult a qualified healthcare provider regarding your health.

##👤 Developer
Developer Name: Bipin Kumar

