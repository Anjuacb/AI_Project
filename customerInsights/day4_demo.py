from banking_tools import(
    get_customer_details,
    calculate_monthly_income,
    calculate_debt_to_income
)

from langchain_service import generate_banking_summary

customer=get_customer_details("C1001")

#.model_dump() converts a model instance into a standard Python dictionary.
customer_data=customer.model_dump()
print(customer_data)

customer_data["monthly_income"]=(
    calculate_monthly_income(customer.annual_income)
)

customer_data["debt_to_income_ratio"]=(
    calculate_debt_to_income(customer.annual_income, customer.monthly_debt)
)

response = generate_banking_summary(customer_data)

print("STRUCTURED BANKING SUMMARY:")

print(response.model_dump_json(indent=4))