import streamlit as st
import numpy as np
import joblib
import os

st.set_page_config(page_title="Eco-KMPL Predictor", page_icon="🌿")

@st.cache_resource
def load_model():
    if os.path.exists('KMPL_Predictor.joblib'):
        return joblib.load('KMPL_Predictor.joblib')
    return None

model = load_model()

st.title("🌿 EcoDrive: KMPL & Emission Tracker")
st.write("AI-powered tool for sustainable transport analysis.")

st.sidebar.header("🚗 Vehicle Specs")
w_kg = st.sidebar.number_input("Vehicle Weight (KG):", 700, 3000, 1200)
hp_in = st.sidebar.slider("Horsepower (HP):", 40, 300, 110)
dist_km = st.sidebar.number_input("Trip Distance (KM):", 1, 1000, 100)

if st.sidebar.button("Calculate Impact"):
    if model:
        kmpl_pred = model.predict([[w_kg, hp_in]])[0]
        
        fuel_used = dist_km / kmpl_pred
        co2_val = fuel_used * 2.31
        
        st.write("---")
        col1, col2, col3 = st.columns(3)
        col1.metric("Predicted Mileage", f"{round(kmpl_pred, 2)} KM/L")
        col2.metric("CO₂ Emitted", f"{round(co2_val, 2)} KG")
        col3.metric("Fuel Used", f"{round(fuel_used, 2)} Liters")

        st.info(f"🌳 To offset the carbon from this trip, you would need to plant approximately **{round(co2_val/21, 2)}** trees.")
        
        st.bar_chart({"Result": [kmpl_pred, co2_val]}, height=300)
        st.caption("Green Bar: KMPL | Blue Bar: CO2 Emission (KG)")
    else:
        st.error("Error: 'KMPL_Predictor.joblib' file not found!")