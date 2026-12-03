
from typing import TypedDict

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from app.config import OPENAI_API_KEY, MODEL_NAME


# 1. Define the state schema
class AgentState(TypedDict):
    question: str
    answer: str


# 2. Initialize the LLM
llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=OPENAI_API_KEY,
    temperature=0
)


# 3. Define the prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional AI assistant
        specializing in software engineering.

        Instructions:
        1. Explain concepts in simple English.
        2. Provide practical examples.
        3. Structure your answers clearly.
        4. Avoid unnecessary technical jargon.
        5. If you don't know something, say so.
        """
    ),
    (
        "human",
        "{question}"
    )
])


# 4. Create LangChain pipeline
chain = prompt | llm | StrOutputParser()


# 5. Define LangGraph node
def agent_node(state: AgentState):

    question = state["question"]

    response = chain.invoke({
        "question": question
    })

    return {
        "answer": response
    }
