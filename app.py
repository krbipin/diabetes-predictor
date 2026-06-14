import streamlit as st
import pickle
import numpy as np

# Load the trained model and scaler safely
with open('diabetes_model.sav', 'rb') as f:
    model = pickle.load(f)

with open('scaler.sav', 'rb') as f:
    scaler = pickle.load(f)

# Set the app title and page configuration
st.set_page_config(page_title="SwasthyaAI", layout="centered")
st.title("🩺 SwasthyaAI: Diabetes Risk Predictor")
st.write("A society-welfare AI tool to check early risks of diabetes. Please enter the health details below:")

# Create input fields using two columns
col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies (0 if Male)", min_value=0, max_value=20, value=0)
    glucose = st.number_input("Glucose Level", min_value=0, max_value=300, value=120)
    blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=80)
    skin_thickness = st.number_input("Skin Thickness (mm)", min_value=0, max_value=100, value=20)

with col2:
    insulin = st.number_input("Insulin Level", min_value=0, max_value=900, value=80)
    bmi = st.number_input("BMI (Body Mass Index)", min_value=0.0, max_value=70.0, value=25.0, format="%.1f")
    dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, format="%.3f")
    age = st.number_input("Age (Years)", min_value=1, max_value=120, value=30)

# Prediction logic
if st.button("Predict Risk Status"):
    
    # Create an input array from user-entered values
    input_data = np.array([
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        dpf,
        age
    ]).reshape(1, -1)

    # Scale the input data using the saved scaler
    input_data_scaled = scaler.transform(input_data)

    # Generate prediction using the trained model
    prediction = model.predict(input_data_scaled)

    # Display the prediction result
    if prediction[0] == 1:
        st.error("⚠️ High Risk: Report indicate a high probability of Diabetes. Please consult a doctor.")
    else:
        st.success("✅ Low Risk: Great! Your reports indicate a low risk of Diabetes. Maintain a healthy lifestyle!")

# Add footer and disclaimer
st.markdown("---")
st.caption("Disclaimer: This tool is for educational and social awareness purposes only. It is not a replacement for professional medical advice.")