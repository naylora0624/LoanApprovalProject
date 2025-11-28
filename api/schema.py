# This code ensures that our FastAPI app 
# will receive clean, validated data
# that adheres to the expected schema.

from pydantic import BaseModel
from typing import Optional

# define a class for the input data schema
class LoanApplication(BaseModel):
    Gender: Optional[str] = None
    Married: Optional[str] = None
    Dependents: Optional[str] = None
    Education: Optional[str] = None
    Self_Employed: Optional[str] = None
    ApplicantIncome: Optional[float] = None
    CoapplicantIncome: Optional[float] = None
    LoanAmount: Optional[float] = None
    Loan_Amount_Term: Optional[float] = None
    Credit_History: Optional[float] = None
    Property_Area: Optional[str] = None