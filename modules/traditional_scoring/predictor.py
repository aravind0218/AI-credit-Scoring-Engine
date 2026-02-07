import pandas as pd
import numpy as np
from .model_loader import get_model_and_explainer

def predict_traditional_risk(data_dict):
    model, explainer = get_model_and_explainer()
    
    # Prepare Input
    df = pd.DataFrame([data_dict])
    
    # 1. Predict Probability
    prob_default = float(model.predict_proba(df)[0][1])
    
    # 2. Determine Risk Category
    if prob_default < 0.3:
        category = "Low"
        decision = "Approve"
    elif prob_default < 0.7:
        category = "Medium"
        decision = "Manual Review"
    else:
        category = "High"
        decision = "Reject"
        
    # 3. Generate "Why?" (SHAP)
    shap_values = explainer.shap_values(df)
    
    # Handle SHAP output format (can vary by version)
    vals = shap_values[0] if isinstance(shap_values, list) else shap_values
    
    # Map SHAP values to Feature Names
    feature_importance = pd.DataFrame(list(zip(df.columns, vals)), columns=['feature', 'shap_value'])
    risk_drivers = feature_importance.sort_values(by='shap_value', ascending=False).head(3)
    
    explanations = []
    for _, row in risk_drivers.iterrows():
        if row['shap_value'] > 0: # Only list features increasing risk
            feat = row['feature']
            val = df[feat].values[0]
            
            if feat == 'cibil_score': msg = f"Low Credit Score ({int(val)})"
            elif feat == 'emi_ratio': msg = f"High EMI Burden ({int(val)}%)"
            elif feat == 'job_tenure_years': msg = f"Unstable Job History ({round(val, 1)} yrs)"
            elif feat == 'prev_defaults': msg = f"History of Defaults ({int(val)})"
            else: msg = f"{feat} is a risk factor"
            
            explanations.append(msg)
            
    if not explanations:
        explanations = ["Profile looks solid. No major risk factors."]

    return {
        "risk_score": int(prob_default * 100),
        "risk_category": category,
        "decision": decision,
        "key_factors": explanations
    }