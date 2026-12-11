
#This code represents iVerify Day 3 functionality independently

from prompts import build_customer_prompt
from llm_client import generate_response

#Verifies customer information is included in the generated prompt
def test_customer_prompt():
    data={
        "customer_id" : "C1001",
        "monthly_income" : 8000
    }

    prompt =build_customer_prompt(data)

    assert "C1001" in prompt
    assert "8000" in prompt

#Verifies the client returns the expected simulation marker
def test_mock_response():

    response=generate_response(
        "summarize customer C1001"
    )

    assert "[SIMULATED RESPONSE]" in response