import pandas as pd
import numpy as np
import xgboost as xgb
import shap
from sklearn.model_selection import train_test_split

# Global variable to hold the trained model
_MODEL = None
_EXPLAINER = None

def get_model_and_explainer():
    global _MODEL, _EXPLAINER
    
    if _MODEL is not None:
        return _MODEL, _EXPLAINER
    
    print("⚡ Training Simulation Model...")
    
    # 1. Simulate Bank Data
    np.random.seed(42)
    n_samples = 1000
    data = pd.DataFrame({
        'income_annum': np.random.normal(800000, 200000, n_samples),
        'cibil_score': np.random.normal(700, 50, n_samples),
        'loan_amount': np.random.normal(2000000, 500000, n_samples),
        'emi_ratio': np.random.uniform(20, 60, n_samples),
        'job_tenure_years': np.random.exponential(5, n_samples),
        'prev_defaults': np.random.choice([0, 1, 2], n_samples, p=[0.8, 0.15, 0.05])
    })

    # Create Target (0=Approve, 1=Reject)
    data['default_risk'] = (
        (data['cibil_score'] < 650).astype(int) +
        (data['emi_ratio'] > 50).astype(int) +
        (data['prev_defaults'] > 0).astype(int)
    )
    data['default_risk'] = data['default_risk'].apply(lambda x: 1 if x >= 1 else 0)

    X = data.drop('default_risk', axis=1)
    y = data['default_risk']
    
    # 2. Train XGBoost
    model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    model.fit(X, y)
    
    _MODEL = model
    
    # 3. Initialize SHAP
    # Using TreeExplainer for fast, exact explanations
    _EXPLAINER = shap.TreeExplainer(model)
    
    print("✅ Model Trained & Loaded.")
    return _MODEL, _EXPLAINER