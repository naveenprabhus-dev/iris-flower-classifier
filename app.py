
import streamlit as st
import pandas as pd
import joblib

# Import custom feature engineering function
from model_utils import create_new_features

# Load trained pipeline
@st.cache_resource
def load_model():
    return joblib.load("iris_flower_pipeline.joblib")

model = load_model()

# Page configuration
st.set_page_config(
    page_title="Iris Flower Classifier",
    page_icon="🌸",
    layout="centered"
)

# App title
st.title("🌸 Iris Flower Classification")
st.write("Predict the Iris flower species using machine learning.")

st.divider()

# Input section
st.subheader("Enter Flower Measurements")

col1, col2 = st.columns(2)

with col1:
    sepal_length = st.number_input(
        "Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1
    )
    petal_length = st.number_input(
        "Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4
    )

with col2:
    sepal_width = st.number_input(
        "Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5
    )
    petal_width = st.number_input(
        "Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2
    )

# Prediction
if st.button("Predict Iris Species", type="primary"):
    input_data = pd.DataFrame([{
        "sepal length (cm)": sepal_length,
        "sepal width (cm)": sepal_width,
        "petal length (cm)": petal_length,
        "petal width (cm)": petal_width
    }])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Species: {str(prediction).title()}")
