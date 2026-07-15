import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from tools import tools

# Load .env variables
load_dotenv()

# Create OpenAI LLM
llm = ChatOpenAI(
    model="gpt-5-mini",
    temperature=0
)


llm_with_tools = llm.bind_tools(tools)