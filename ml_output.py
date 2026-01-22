import streamlit as st
import requests

st.title("Iris Prediction App")

sl = st.number_input("Sepal Length")
sw = st.number_input("Sepal Width")
pl = st.number_input("Petal Length")
pw = st.number_input("Petal Width")

if st.button("Predict"):
    payload = {
        "sepal_length": sl,
        "sepal_width": sw,
        "petal_length": pl,
        "petal_width": pw
    }
    response = requests.post("http://kerikumamlflowimage.eastus.azurecontainer.io:8900/predict", json=payload)
    st.write("Prediction:", response.json()["prediction"])
 