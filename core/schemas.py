from pydantic import BaseModel, Field, validator
from typing import List, Optional

# Input Schema
class LoanApplication(BaseModel):
    income_annum: float = Field(..., gt=0, description="Annual Income in INR")
    cibil_score: int = Field(..., ge=300, le=900, description="Credit Bureau Score")
    loan_amount: float = Field(..., gt=0)
    emi_ratio: float = Field(..., ge=0, le=100, description="Existing EMI burden as % of income")
    job_tenure_years: float = Field(..., ge=0)
    prev_defaults: int = Field(..., ge=0)
    sms_data: Optional[List[str]] = None 

    @validator('cibil_score')
    def check_cibil(cls, v):
        if v < 300 or v > 900:
            raise ValueError('CIBIL must be between 300 and 900')
        return v

# Output Schema (Standardized Response)
class RiskPredictionResponse(BaseModel):
    decision: str
    risk_score: int
    risk_category: str
    scoring_source: str
    explanations: List[str]