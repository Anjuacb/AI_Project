
# This code represents Execute banking functions and display results

import json
from banking_tools import (
    get_customer_details,
    calculate_monthly_income,
    calculate_debt_to_income,
)

customer = get_customer_details("C1001")
monthly_income = calculate_monthly_income(customer.annual_income)

dti=calculate_debt_to_income(customer.annual_income,customer.monthly_debt)

result={
    "customer":customer.model_dump(),
    "monthly_income":monthly_income,
    "debt_to_income_ratio":dti
}

print(json.dumps(result,indent=4))