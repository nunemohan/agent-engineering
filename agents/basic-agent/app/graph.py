
from langgraph.graph import StateGraph, START, END

from app.nodes import AgentState, agent_node

# Step 1: Create StateGraph
builder = StateGraph(AgentState)


# Step 2: Register the agent node
builder.add_node("agent", agent_node)


# Step 3: Define the execution flow
builder.add_edge(START, "agent")

builder.add_edge("agent", END)


# Step 4: Compile the graph
agent_graph = builder.compile()