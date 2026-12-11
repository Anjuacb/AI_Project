
# this code represents Verify banking functionality

import pytest
from pydantic import ValidationError
from models import Customer

from banking_tools import(
    get_customer_details,
    calculate_monthly_income,
    calculate_debt_to_income
)
def test_valid_customer():
    customer=get_customer_details("C1001")
    assert customer.name=="Anju"

def test_invalid_customer():
    with pytest.raises(ValueError):
        get_customer_details("C9999")

def test_monthly_income():
    assert calculate_monthly_income(96000) == 8000

def test_debt_to_income():
    assert calculate_debt_to_income(96000,2240) == 28

def test_invalid_income():
    with pytest.raises(ValueError):
        calculate_monthly_income(0)

def test_invalid_credit_score():
    data=get_customer_details("C1001").model_dump()
    data["credit_score"]=950
    with pytest.raises(ValidationError):
        Customer(**data)