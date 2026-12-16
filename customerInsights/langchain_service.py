import json
import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_aws import ChatBedrockConverse

from prompts import SYSTEM_PROMPT
from response_models import BankingSummary

#Creates a reusable template containing system and human messages. We are reusing the system prompt from Day 3.
PROMPT=ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human","{customer_data}" )
])

def mock_model(prompt_value:ChatPromptTemplate)->BankingSummary:
    messages=prompt_value.to_messages()
    #messages[-1] : Retrieves the last element in the list, which is our HumanMessage
    # .content Extracts the actual text content from the message object.
    # json.loads() Converts the JSON string into a Python dictionary.
    data=json.loads(messages[-1].content)
    return BankingSummary(
        customer_id=data["customer_id"],
        annual_income=data["annual_income"],
        outstanding_loan=data["outstanding_loan"],
        debt_to_income_ratio=data["debt_to_income_ratio"],
        summary="Simulated customer financial summary.",
        missing_information=[]
    )

#validation method services the purpose to ensure that returned financial values match our original banking data.
#Pydantic validates the schema, but it cannot independently determine whether financial values are factually correct.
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
        #Dynamically retrieves an attribute from an object. getattr(result,field) = result.annual_income
        if getattr(result,field)!= customer_data[field]:
            raise ValueError(
                f"Incorrect financial data:{field}"
            )

def generate_banking_summary(
    customer_data: dict,
    mock: bool = True
) -> BankingSummary:

    if mock:
        #Here, RunnableLambda(mock_model) It converts a regular Python function into a LangChain-compatible runnable component.
        #Notice that we are writing:RunnableLambda(mock_model) not RunnableLambda(mock_model()) We are passing the function itself, not executing it.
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

    # The result of def mock_model(prompt_value:ChatPromptTemplate){} method comes here
    result = chain.invoke({
        #json.dumps(customer_data) mean json string
        "customer_data": json.dumps(customer_data)
    })

    #For better understanding, imagine removing the pipe operator and manually executing each component.
    # instead of line 79 to 85 we can also write this way
    # input_data ={
    #     "customer_data" : json.dumps(customer_data)
    # }
    #
    # #Excute the first component
    # prompt_value= PROMPT.invoke(input_data)
    #
    # result=model.invoke(prompt_value)

    validate_financial_data(result, customer_data)

    return result
