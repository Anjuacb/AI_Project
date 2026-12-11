
#This code represents Connect Day 2 banking functions with Day 3 AI functionality

from banking_tools import(
    get_customer_details,
    calculate_monthly_income,
    calculate_debt_to_income
)

from prompts import build_customer_prompt
from llm_client import generate_response

customer=get_customer_details("C1001")

#customer.model_dump() is a method from the Pydantic library (v2) that converts a Pydantic model object into a standard Python dictionary (dict).
customer_data=customer.model_dump()

customer_data["monthly_income"]=(
    calculate_monthly_income(customer.annual_income)
)

customer_data["debt_to_income_ratio"]=(
    calculate_debt_to_income(
        customer.annual_income,customer.monthly_debt)
)

prompt=build_customer_prompt(customer_data)

print("PROMPT SENT TO LLM CLIENT:")
print(prompt)

response=generate_response(prompt)

print("\nLLM CLIENT RESPONSE:")
print(response)
