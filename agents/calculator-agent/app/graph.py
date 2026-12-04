from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent

from app.tools import calculator_tools
from app.config import OPENAI_API_KEY, MODEL_NAME


# Initialize the LLM
llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=OPENAI_API_KEY,
    temperature=0
)

# Bind tools to the agent
agent = create_react_agent(
    model=llm,
    tools=calculator_tools
)