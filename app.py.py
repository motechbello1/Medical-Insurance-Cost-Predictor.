import streamlit as st
import joblib
import numpy as np

# Load Model
model = joblib.load('insurance_model.pkl')

st.title("🏥 Medical Insurance Cost Predictor")
st.write("Estimate your annual medical charges using AI.")

# Layout
col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 100, 25)
    bmi = st.slider("BMI (Body Mass Index)", 15.0, 50.0, 25.0)
    children = st.slider("Number of Children", 0, 10, 0)

with col2:
    sex = st.radio("Sex", ["Male", "Female"])
    smoker = st.radio("Smoker?", ["Yes", "No"])
    region = st.selectbox("Region", ["Southwest", "Southeast", "Northwest", "Northeast"])

if st.button("Predict Cost"):
    # Convert inputs to numbers (Matching the Cell 4 encoding)
    p_sex = 1 if sex == "Female" else 0
    p_smoker = 1 if smoker == "Yes" else 0
    
    region_map = {"Southwest": 0, "Southeast": 1, "Northwest": 2, "Northeast": 3}
    p_region = region_map[region]

    # Predict
    input_data = np.array([[age, p_sex, bmi, children, p_smoker, p_region]])
    prediction = model.predict(input_data)
    
    st.success(f"Estimated Annual Cost: ${prediction[0]:,.2f}")