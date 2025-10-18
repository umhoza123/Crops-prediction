import pickle
import numpy as np
import streamlit as st

# Load the trained model
with open(r'C:\Users\Rachel\Desktop\123\saving.pkl', 'rb') as f:
    model = pickle.load(f)

# App title and description
st.title("🌾 Crop Prediction")
st.write("Fill in the following information:")

# Input fields
N = st.number_input("Nitrogen Level (N)", min_value=0.0, step=0.1)
P = st.number_input("Phosphorus (P)", min_value=0.0, step=0.1)
K = st.number_input("Potassium (K)", min_value=0.0, step=0.1)
temp = st.number_input("Temperature (°C)", step=0.1)
hum = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, step=0.1)
rain = st.number_input("Rainfall (cm)", min_value=0.0, step=0.1)

# Prediction button
if st.button("Predict"):
    data = np.array([[N, P, K, temp, hum, rain]])
    pred = model.predict(data)
    st.success(f"🌱 Predicted Crop: **{pred[0]}**")
