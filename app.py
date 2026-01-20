import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.set_page_config(page_title="Customer Purchase Prediction", layout="centered")

st.title("🛒 Customer Purchase Prediction")
st.write("Predict whether a customer will purchase based on input features.")

age = st.number_input("Age", min_value=18, max_value=100, value=25)
gender = st.selectbox("Gender", ["Male", "Female"])
income = st.number_input("Annual Income", value=30000)
score = st.slider("Spending Score", 1, 100, 50)
prev_purchases = st.number_input("Previous Purchases", min_value=0, value=1)

gender_encoded = 1 if gender == "Male" else 0

if st.button("Predict"):
    input_data = np.array([[age, gender_encoded, income, score, prev_purchases]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)[0]

    if prediction == 1:
        st.success("✅ Prediction: Customer WILL Purchase")
    else:
        st.error("❌ Prediction: Customer will NOT Purchase")
