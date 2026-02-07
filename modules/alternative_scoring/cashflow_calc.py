import pandas as pd

def calculate_monthly_metrics(df):
    """
    Calculates detailed financial health metrics from transaction dataframe.
    """
    if df.empty:
        return {"total_inflow": 0, "total_outflow": 0, "savings_ratio": 0, "salary_detected": False}

    # 1. Total Inflow (Credits)
    credits = df[df['type'] == 'credited']
    total_inflow = credits['amount'].sum() if not credits.empty else 0
    
    # 2. Total Outflow (Debits)
    debits = df[df['type'] == 'debited']
    total_outflow = debits['amount'].sum() if not debits.empty else 0
    
    # 3. Savings Ratio
    savings_ratio = 0
    if total_inflow > 0:
        savings_ratio = (total_inflow - total_outflow) / total_inflow

    # 4. Salary Check
    salary_detected = False
    if not credits.empty:
        # Check if 'salary' keyword exists in any credit category
        if credits['category'].str.contains('Salary', case=False).any():
            salary_detected = True

    return {
        "total_inflow": total_inflow,
        "total_outflow": total_outflow,
        "savings_ratio": savings_ratio,
        "salary_detected": salary_detected
    }