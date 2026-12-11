
#This code represents Customer retrieval and financial calculations

from models import Customer

CUSTOMERS={
    "C1001": Customer(
        customer_id="C1001",
        name="Anju",
        annual_income=96000,
        credit_score=742,
        outstanding_loan=32500,
        monthly_debt=2240
    ),
    "C1002": Customer(
            customer_id="C1002",
            name="Pavu",
            annual_income=72000,
            credit_score=710,
            outstanding_loan=18000,
            monthly_debt=1800
    ),
}

def get_customer_details(customer_id: str) -> Customer:
    if customer_id not in CUSTOMERS:
        raise ValueError("Customer not found")
    return CUSTOMERS[customer_id]

def calculate_monthly_income(annual_income: float) -> float:
    if annual_income <= 0:
        raise ValueError("Annual income must be positive")
    return round(annual_income/12, 2)

def calculate_debt_to_income(
        annual_income: float,
        monthly_debt: float
)->float:
    if annual_income <= 0:
        raise ValueError("Annual income must be positive")
    if monthly_debt <= 0:
        raise ValueError("Monthly debt must be positive")
    monthly_income = annual_income/12
    return round(monthly_debt/monthly_income * 100,2)