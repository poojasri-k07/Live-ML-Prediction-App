
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("churn_pipeline.joblib")

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Churn Prediction")
st.write("Predict whether a telecom customer is likely to leave the service.")

# Sample customer details
sample = {
    "gender": "Female",
    "SeniorCitizen": 0,
    "Partner": "No",
    "Dependents": "No",
    "tenure": 2,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 75.0,
    "TotalCharges": 150.0
}

# Initialize input values
for key, value in sample.items():
    if key not in st.session_state:
        st.session_state[key] = value

# Sample input button
# Function to load sample input
def load_sample():
    for key, value in sample.items():
        st.session_state[key] = value

# Sample input button
st.button("✨ Try Sample Input", on_click=load_sample)

st.subheader("Enter Customer Information")

with st.form("churn_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender", ["Male", "Female"], key="gender")
        senior = st.selectbox("Senior Citizen", [0, 1], key="SeniorCitizen")
        partner = st.selectbox("Partner", ["Yes", "No"], key="Partner")
        dependents = st.selectbox("Dependents", ["Yes", "No"], key="Dependents")
        tenure = st.number_input("Tenure (months)", min_value=0, max_value=100, key="tenure")
        phone = st.selectbox("Phone Service", ["Yes", "No"], key="PhoneService")
        multiple = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"], key="MultipleLines")

    with col2:
        internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"], key="InternetService")
        security = st.selectbox("Online Security", ["Yes", "No", "No internet service"], key="OnlineSecurity")
        backup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"], key="OnlineBackup")
        device = st.selectbox("Device Protection", ["Yes", "No", "No internet service"], key="DeviceProtection")
        tech = st.selectbox("Tech Support", ["Yes", "No", "No internet service"], key="TechSupport")
        streaming_tv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"], key="StreamingTV")

    with col3:
        streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"], key="StreamingMovies")
        contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"], key="Contract")
        paperless = st.selectbox("Paperless Billing", ["Yes", "No"], key="PaperlessBilling")

        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ],
            key="PaymentMethod"
        )

        monthly = st.number_input("Monthly Charges", min_value=0.0, key="MonthlyCharges")
        total = st.number_input("Total Charges", min_value=0.0, key="TotalCharges")

    submitted = st.form_submit_button("🔍 Predict Churn")

if submitted:

    input_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": device,
        "TechSupport": tech,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ Customer is likely to churn.")
    else:
        st.success("✅ Customer is likely to stay.")
