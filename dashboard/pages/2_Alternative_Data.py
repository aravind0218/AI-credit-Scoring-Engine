import streamlit as st
import pandas as pd
import json
import os
import sys

# Add parent directory to path so we can import modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from modules.alternative_scoring.sms_parser import parse_sms_batch
from modules.alternative_scoring.cashflow_calc import calculate_monthly_metrics

st.set_page_config(page_title="Alternative Data Visualizer", layout="wide")

st.title("📲 Alternative Data Inspector")
st.markdown("Use this tool to audit how the **Cashflow Engine** parses raw SMS text.")

# Load Dummy Data
try:
    with open('data/dummy_sms_logs.json', 'r') as f:
        default_logs = json.load(f)
except FileNotFoundError:
    default_logs = ["No dummy data found in data/dummy_sms_logs.json"]

# Input Area
st.subheader("Raw SMS Logs")
sms_input = st.text_area("Paste SMS logs here (JSON list format or raw lines):", 
                         value=json.dumps(default_logs, indent=2), 
                         height=200)

if st.button("Parse & Analyze"):
    try:
        # Convert string input to list
        import ast
        sms_list = ast.literal_eval(sms_input)
        
        # 1. Parse
        df = parse_sms_batch(sms_list)
        
        # 2. Calculate
        metrics = calculate_monthly_metrics(df)
        
        # --- Visualization ---
        st.divider()
        
        # Top Metrics
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Inflow", f"₹{metrics['total_inflow']:,.0f}")
        m2.metric("Total Outflow", f"₹{metrics['total_outflow']:,.0f}")
        m3.metric("Savings Ratio", f"{metrics['savings_ratio']*100:.1f}%")
        
        if metrics['salary_detected']:
            st.success("✅ SALARY DETECTED - Stability Bonus Applied")
        else:
            st.warning("⚠️ No clear salary detected")
            
        # Dataframe View
        st.subheader("Structured Transaction Data")
        st.dataframe(df, use_container_width=True)
        
        # Pie Chart of Categories
        if not df.empty:
            st.subheader("Spending Categories")
            cat_counts = df['category'].value_counts()
            st.bar_chart(cat_counts)
            
    except Exception as e:
        st.error(f"Error parsing data: {e}")