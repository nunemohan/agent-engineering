
from app.graph import agent_graph

print("LangGraph initialized successfully!")

result = agent_graph.invoke({
    "question": "Explain LangGraph in simple English.",
    "answer": ""
})

print("\nAgent Response:")
print(result["answer"])
