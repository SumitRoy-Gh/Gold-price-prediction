import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('gold_model.pkl', 'rb'))


st.set_page_config(page_title="Gold Price Predictor", layout="centered")

st.title("💰 Gold Price Prediction App")
st.write("Enter the input features below:")

# Example inputs (CHANGE according to your dataset)
spx = st.number_input("SPX")
uso = st.number_input("USO")
slv = st.number_input("SLV")
eur_usd = st.number_input("EUR/USD")

# Predict button
if st.button("Predict Price"):
    input_data = np.array([[spx, uso, slv, eur_usd]])


    prediction = model.predict(input_data)

    st.success(f"Predicted Gold Price: {prediction[0]:.2f}")