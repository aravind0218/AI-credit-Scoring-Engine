import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Portfolio Overview", layout="wide")

st.title("📊 Portfolio Risk Dashboard")

# Simulate a database of recent applications
# In a real app, this would fetch from a SQL database
data = pd.DataFrame({
    'Applicant_ID': [f"APP-{i}" for i in range(1001, 1021)],
    'Income': np.random.randint(300000, 2000000, 20),
    'Risk_Score': np.random.randint(0, 100, 20),
    'Status': np.random.choice(['Approved', 'Rejected', 'Manual Review'], 20)
})

# Top Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Applications (Today)", "20")
col2.metric("Approval Rate", "65%", "+2%")
col3.metric("Avg Risk Score", "42", "-5 (Better)")

st.divider()

# Charts
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Risk Distribution")
    st.bar_chart(data['Status'].value_counts())

with col_chart2:
    st.subheader("Income vs Risk")
    st.scatter_chart(data, x='Income', y='Risk_Score')

st.subheader("Recent Applications")
st.dataframe(data, use_container_width=True)