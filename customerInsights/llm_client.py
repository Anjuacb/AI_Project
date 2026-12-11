
# Communicate with the LLM or return a simulated response

import os
import boto3

from prompts import SYSTEM_PROMPT

#attempts a real Bedrock API call
def generate_response(
        user_prompt:str,
        mock: bool=True)-> str:

    if mock:
        return("[SIMULATED RESPONSE]\n"
           "Customer information received successfully.\n"
           "Live LLM inference has not been executed."
        )

    #Reads the model ID from an environment variable
    model_id = os.getenv("BEDROCK_MODEL_ID")

    if not model_id:
        raise ValueError("BEDROCK_MODEL_ID is required")

    #creating a client for invoking foundation models through Bedrock
    client = boto3.client(
        "bedrock-runtime",
        region_name=os.getenv("AWS_REGION","us-east-1")
    )

    #Sends our system instructions, user message and inference configuration to the selected model
    response =client.converse(
        #Identifies the model to invoke
        modelId=model_id,

        #System instructions
        system=[
            {"text": SYSTEM_PROMPT}
        ],

        #Conversation messages
        messages=[
            {
                "role":"user",
                "content":[
                    {"text":user_prompt}
                ]
            }
        ],


        inferenceConfig={
            #Maximum generated output tokens
            "maxTokens":300,
            #Influences response randomness
            "temperature":0.1
        }
    )

    #Extracts the generated text from the nested response dictionary, assuming the first content block contains text.
    return response["output"]["messages"]["content"][0]["text"]