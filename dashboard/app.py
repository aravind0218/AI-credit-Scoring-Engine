import streamlit as st
import requests
import pandas as pd

# CONFIG
API_URL = "http://localhost:8000/predict_risk"

st.set_page_config(page_title="CreditVerify AI", layout="wide")

st.title("🏦 CreditVerify AI: Risk & Explanation Engine")
st.markdown("---")

# LAYOUT: Sidebar for inputs
with st.sidebar:
    st.header("📝 Loan Application")
    
    income = st.number_input("Annual Income (₹)", value=800000, step=10000)
    cibil = st.slider("CIBIL Score", 300, 900, 600) # Default low to test
    loan_amt = st.number_input("Loan Amount (₹)", value=1500000)
    emi_ratio = st.slider("EMI Ratio (%)", 10, 80, 45)
    tenure = st.number_input("Job Tenure (Years)", value=2.0)
    defaults = st.number_input("Previous Defaults", value=1)
    
    st.subheader("📲 Alternative Data (Optional)")
    use_sms = st.checkbox("Attach SMS Logs for Cashflow Check")
    
    predict_btn = st.button("Analyze Application")

# LOGIC
if predict_btn:
    # Prepare Payload
    payload = {
        "income_annum": income,
        "cibil_score": cibil,
        "loan_amount": loan_amt,
        "emi_ratio": emi_ratio,
        "job_tenure_years": tenure,
        "prev_defaults": defaults,
        "sms_data": []
    }
    
    if use_sms:
        # Simulate some dummy SMS data
        payload["sms_data"] = [
            "Acct XX123 credited with Rs. 50,000 Salary for Oct",
            "Acct XX123 debited Rs. 2,000 for groceries",
            "Acct XX123 credited with Rs. 50,000 Salary for Nov",
            "UPI transaction of INR 5000 credited by Rahul"
        ]
        
    try:
        response = requests.post(API_URL, json=payload)
        result = response.json()
        
        # --- DISPLAY RESULTS ---
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Decision")
            status = result['decision']
            
            if "Approve" in status:
                st.success(f"✅ {status}")
            elif "Manual" in status:
                st.warning(f"⚠️ {status}")
            else:
                st.error(f"🛑 {status}")
                
            st.metric("Default Probability", f"{result['risk_score']}%")
            st.caption(f"Source: {result['scoring_source']}")

        with col2:
            st.subheader("🔍 Explainability (Why?)")
            for factor in result['explanations']:
                st.info(f"👉 {factor}")
                
            if result['scoring_source'].startswith("Alternative"):
                st.success("Note: Traditional rejection was overridden due to healthy Salary credits found in SMS logs.")
                
    except Exception as e:
        st.error(f"Error connecting to API. Is 'main.py' running? \n\n{e}")

else:
    st.info("👈 Enter applicant details in the sidebar to begin.")