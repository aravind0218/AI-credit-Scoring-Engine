import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# Import Schemas for Validation
from core.schemas import LoanApplication, RiskPredictionResponse

# Import Modular Logic
from modules.traditional_scoring.predictor import predict_traditional_risk
from modules.alternative_scoring.alt_score import get_alternative_score

app = FastAPI(
    title="CreditVerify AI",
    description="Bank-Grade Credit Scoring Engine with Explainability & Alternative Data",
    version="1.0.0"
)

# Enable CORS (Critical for Streamlit/Frontend to talk to this API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "active", "system": "CreditVerify AI Engine"}

@app.post("/predict_risk", response_model=RiskPredictionResponse)
def predict_risk(application: LoanApplication):
    """
    Main Logic Flow:
    1. Validate Input (Pydantic)
    2. Run Traditional XGBoost Model
    3. If 'High Risk' BUT 'SMS Data' is present -> Run Alternative Engine
    4. Return merged decision with explanations
    """
    
    # Convert Pydantic model to dictionary
    data_dict = application.dict()
    sms_data = data_dict.pop('sms_data', None)
    
    # --- PHASE 1: Traditional Scoring ---
    try:
        trad_result = predict_traditional_risk(data_dict)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model Error: {str(e)}")
    
    final_decision = trad_result['decision']
    final_score = trad_result['risk_score']
    final_category = trad_result['risk_category']
    source = "Traditional Bureau Data"
    explanations = trad_result['key_factors']
    
    # --- PHASE 2: The "Second Chance" Waterfall ---
    # Only run if user is rejected/high-risk AND provided alternative data
    if final_category == "High" and sms_data:
        print("⚡ Triggering Alternative Data Engine...")
        
        alt_score = get_alternative_score(sms_data)
        
        # LOGIC: A strong cashflow score (>750) overrides a bad history
        if alt_score > 750:
            final_decision = "Manual Review (Upgraded)"
            final_score = 50 # Reset risk to neutral
            final_category = "Medium"
            source = f"Alternative Data (Cashflow Score: {alt_score})"
            
            # Add specific explanation
            explanations.insert(0, "✅ Strong Monthly Cashflow detected (Overrides Bureau History)")
            
    return {
        "decision": final_decision,
        "risk_score": final_score,
        "risk_category": final_category,
        "scoring_source": source,
        "explanations": explanations
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)