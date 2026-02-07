import os

class Settings:
    # Project Info
    PROJECT_NAME: str = "CreditVerify AI"
    VERSION: str = "1.0.0"
    
    # Risk Thresholds (Centralized control for the Bank)
    # 0.0 - 1.0 Probability Scale
    RISK_THRESHOLD_LOW: float = 0.3
    RISK_THRESHOLD_HIGH: float = 0.7
    
    # Alternative Data Thresholds
    MIN_CASHFLOW_SCORE: int = 750  # Score needed to override a rejection
    
    # Paths
    MODEL_PATH: str = os.path.join("modules", "traditional_scoring", "xgb_model.json")
    DATA_PATH: str = os.path.join("data", "bank_data.csv")

settings = Settings()