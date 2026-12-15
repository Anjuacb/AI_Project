import json
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_aws import ChatBedrockConverse

from prompts import SYSTEM_PROMPT
from response_models import BankingSummary

PROMPT=ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human","{customer_data}" )
])

def mock_model(prompt_value:ChatPromptTemplate)->BankingSummary:
    messages=prompt_value.to_messages()
    data=json.loads(messages[-1].content)
    return BankingSummary(
        customer_id=data["customer_id"],
        annual_income=data["annual_income"],
        outstanding_loan=data["outstanding_loan"],
        debt_to_income_ratio=data["debt_to_income_ratio"],
        summary="Simulated customer financial summary.",
        missing_information=[]
    )

def validate_financial_data(
        result:BankingSummary,
        customer_data:dict
)->None:
    fields=[
        "customer_id",
        "annual_income",
        "outstanding_loan",
        "debt_to_income_ratio"
    ]

    for field in fields:
        if getattr(result,field)!= customer_data[field]:
            raise ValueError(
                f"Incorrect financial data:{field}"
            )

def generate_banking_summary(
    customer_data: dict,
    mock: bool = True
) -> BankingSummary:

    if mock:
        #Converts our regular Python function into a LangChain-compatible component.
        model = RunnableLambda(mock_model)

    else:
        model_id = os.getenv("BEDROCK_MODEL_ID")

        if not model_id:
            raise ValueError("BEDROCK_MODEL_ID is required")

        model = ChatBedrockConverse(
            model=model_id,
            region_name=os.getenv(
                "AWS_REGION", "us-east-1"
            ),
            temperature=0.1,
            max_tokens=300
        #Configures a supported live model to return data matching our Pydantic schema.
        ).with_structured_output(BankingSummary)

    #Connects prompt generation and model execution into a chain.
    chain = PROMPT | model

    result = chain.invoke({
        "customer_data": json.dumps(customer_data)
    })

    validate_financial_data(result, customer_data)

    return result