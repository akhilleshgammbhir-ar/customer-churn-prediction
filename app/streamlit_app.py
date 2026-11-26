import json
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Customer Churn Risk Demo", page_icon="📉", layout="centered")
st.title("Customer Churn Risk Assessment")
st.caption("Portfolio demonstration using the IBM Telco Customer Churn sample model.")
st.warning("Educational decision-support demo. A risk score is not a certainty, does not establish causation, and should not be used as the sole basis for customer treatment.")

HERE = Path(__file__).resolve().parent
model_path = HERE / "churn_model.joblib"
meta_path = HERE / "model_metadata.json"
if not model_path.exists() or not meta_path.exists():
    st.error("Model files not found. Run the notebook through the model-saving section first.")
    st.stop()

model = joblib.load(model_path)
metadata = json.loads(meta_path.read_text())
st.write(f"Model: **{metadata['model_name']}** | Demo threshold: **{metadata['threshold']:.2f}**")

with st.form("customer_form"):
    st.subheader("Customer profile")
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior = st.selectbox("Senior citizen", [0, 1], format_func=lambda x: "Yes" if x else "No")
    partner = st.selectbox("Has partner?", ["Yes", "No"])
    dependents = st.selectbox("Has dependents?", ["Yes", "No"])
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    phone = st.selectbox("Phone service", ["Yes", "No"])
    multiple = st.selectbox("Multiple lines", ["No", "Yes", "No phone service"])
    internet = st.selectbox("Internet service", ["DSL", "Fiber optic", "No"])
    security = st.selectbox("Online security", ["No", "Yes", "No internet service"])
    backup = st.selectbox("Online backup", ["No", "Yes", "No internet service"])
    protection = st.selectbox("Device protection", ["No", "Yes", "No internet service"])
    support = st.selectbox("Tech support", ["No", "Yes", "No internet service"])
    tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
    movies = st.selectbox("Streaming movies", ["No", "Yes", "No internet service"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless billing", ["Yes", "No"])
    payment = st.selectbox("Payment method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
    monthly = st.number_input("Monthly charges", min_value=0.0, max_value=300.0, value=70.0)
    total = st.number_input("Total charges", min_value=0.0, max_value=100000.0, value=float(monthly*tenure))
    submitted = st.form_submit_button("Estimate churn probability")

if submitted:
    row = pd.DataFrame([{
        "gender":gender, "SeniorCitizen":senior, "Partner":partner, "Dependents":dependents,
        "tenure":tenure, "PhoneService":phone, "MultipleLines":multiple, "InternetService":internet,
        "OnlineSecurity":security, "OnlineBackup":backup, "DeviceProtection":protection,
        "TechSupport":support, "StreamingTV":tv, "StreamingMovies":movies, "Contract":contract,
        "PaperlessBilling":paperless, "PaymentMethod":payment, "MonthlyCharges":monthly,
        "TotalCharges":total, "ServiceCount":sum(x=="Yes" for x in [phone,multiple,security,backup,protection,support,tv,movies])
    }])
    # Ensure feature order matches the training pipeline.
    row = row[metadata["input_columns"]]
    probability = float(model.predict_proba(row)[0,1])
    st.metric("Estimated churn probability", f"{probability:.1%}")
    if probability >= metadata["threshold"]:
        st.error("Above the demonstration threshold: consider a human-reviewed retention assessment.")
    else:
        st.success("Below the demonstration threshold. Continue normal customer monitoring.")
    st.caption("Threshold is illustrative. Set operational thresholds using campaign capacity, costs, and validation data.")
