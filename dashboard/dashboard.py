# save as dashboard.py
import streamlit as st
import requests

st.set_page_config(page_title="CreditVerify AI", layout="wide")

st.title("🏦 AI Credit Scoring Console")
st.markdown("### Compliance-Ready Decision Support System")

# Sidebar for Input
with st.sidebar:
    st.header("New Application")
    income = st.number_input("Annual Income", value=800000)
    cibil = st.slider("CIBIL Score", 300, 900, 720)
    loan_amt = st.number_input("Loan Amount", value=1500000)
    emi = st.slider("EMI Ratio (%)", 10, 100, 30)
    tenure = st.number_input("Job Tenure (Years)", value=3.0)
    defaults = st.number_input("Previous Defaults", value=0)
    
    if st.button("Analyze Risk"):
        # Call the FastAPI backend (mocked logic here for display)
        # In real life: response = requests.post(api_url, json=data)
        st.session_state['analyzed'] = True

# Main Dashboard Area
if st.session_state.get('analyzed'):
    col1, col2, col3 = st.columns(3)
    
    # 1. Risk Gauge
    with col1:
        st.subheader("Risk Score")
        # Visual trick: Use a metric or gauge chart
        score = 75 # Example
        st.metric(label="Default Probability", value=f"{score}%", delta="-High Risk", delta_color="inverse")
    
    # 2. Decision
    with col2:
        st.subheader("AI Suggestion")
        st.error("⚠️ REJECT")
        st.caption("Human Override Available")
        
    # 3. Explanations (The most important part)
    with col3:
        st.subheader("Why Rejected?")
        st.write("1. **High EMI Ratio**: +18% Risk contribution")
        st.write("2. **Short Tenure**: +9% Risk contribution")
        
    st.divider()
    
    # 4. Feature Importance Plot (Global)
    st.subheader("Global Model Transparency (RBI Audit View)")
    # [Insert SHAP summary plot image here]
    st.info("This plot shows the global features influencing the model, ensuring no prohibited variables (like gender/religion) are being used.")