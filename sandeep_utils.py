from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import os

load_dotenv()

@tool
def calculator(query: str) -> str:
    """Calculate mathematical expressions."""
    return str(eval(query))

def get_llm():
    return ChatOpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com",
        model="deepseek-chat",
        temperature=0
    )

@tool
def weather(city: str):
    """Get weather of a city."""
    return f"The weather in {city} is sunny ☀️"
