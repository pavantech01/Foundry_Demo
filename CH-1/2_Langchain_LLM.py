from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("API_KEY")

llm = init_chat_model(
    model="azure_ai:gpt-5.6-luna",
    api_key=api_key,
    base_url=os.getenv("llm_endpoint")
)

print(llm.invoke("What is the capital of France?"))