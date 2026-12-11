
#this code represents Customer model and data validation

from pydantic import BaseModel,Field

class Customer(BaseModel):
    customer_id:str
    name:str
    annual_income:float=Field(gt=0)
    credit_score: int =Field(ge=300, le=850)
    outstanding_loan:float= Field(ge=0)
    monthly_debt:float=Field(ge=0)
