# 🩺 SwasthyaAI: Diabetes Risk Predictor

A society-welfare AI tool to check early risks of diabetes — powered by Machine Learning.

## 📌 Project Overview
SwasthyaAI is an interactive web application that uses Machine Learning to predict the risk of diabetes based on a user's health parameters. This tool is built for social welfare, enabling people to understand their diabetes risk at an early stage and seek medical attention in time.

## ✨ Features
- 🖥️ **Interactive Web UI** — Streamlit-powered clean interface.
- 🤖 **Pre-trained ML Model** — Trained model saved in .sav format using pickle.
- ⚖️ **Feature Scaling** — Input data is normalized via StandardScaler.
- 🏥 **Medical Disclaimer** — Tool is for awareness only.

## 🧠 How It Works

### Input Features
The app collects 8 health parameters from the user:

| Feature | Description | Range |
| :--- | :--- | :--- |
| Pregnancies | Number of pregnancies (0 for males) | 0 – 20 |
| Glucose Level | Plasma glucose concentration | 0 – 300 |
| Blood Pressure | Diastolic blood pressure (mm Hg) | 0 – 200 |
| Skin Thickness | Triceps skin fold thickness (mm) | 0 – 100 |
| Insulin Level | 2-Hour serum insulin (mu U/ml) | 0 – 900 |
| BMI | Body Mass Index | 0.0 – 70.0 |
| Diabetes Pedigree | Genetic risk score | 0.000 – 3.000 |
| Age | Age in years | 1 – 120 |

### Prediction Pipeline
User Input (8 values) → NumPy Array → StandardScaler → ML Model → Output (0 or 1)

## 🚀 Getting Started
1. **Clone:** `git clone https://github.com/krbipin/diabetes-predictor.git`
2. **Install:** `pip install -r requirements.txt`
3. **Run:** `streamlit run app.py`

## ⚠️ Disclaimer
This tool is for educational purposes only. It is not a substitute for professional medical advice.
