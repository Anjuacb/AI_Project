import pytest
from pydantic import ValidationError

from response_models import BankingSummary

from langchain_service import(
    generate_banking_summary,
    validate_financial_data
)

CUSTOMER_DATA={
    "customer_id" : "C1001",
    "annual_income" : 96000.0,
    "outstanding_loan" : 32500.0,
    "debt_to_income_ratio" : 28.0
}

def test_structured_response():
    result = generate_banking_summary(CUSTOMER_DATA)
    assert isinstance(result,BankingSummary)

def test_financial_values():
    result = generate_banking_summary(CUSTOMER_DATA)

    assert result.customer_id == "C1001"
    assert result.annual_income == 96000.0
    assert result.outstanding_loan == 32500.0
    assert result.debt_to_income_ratio == 28.0

def test_invalid_income():
    data = CUSTOMER_DATA.copy()
    data["annual_income"] = -1000
    with pytest.raises(ValidationError):
        generate_banking_summary(data)

def test_incorrect_financial_data():
    result = generate_banking_summary(CUSTOMER_DATA)
    result.annual_income = 100000.0
    with pytest.raises(ValueError):
        validate_financial_data(result, CUSTOMER_DATA)

def test_unexpected_response_field():
    with pytest.raises(ValidationError):
        BankingSummary(
            **CUSTOMER_DATA,
            summary="Customer Summary",
            loan_approved = True
        )
