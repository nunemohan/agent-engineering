
from app.nodes import chain

response = chain.invoke({
    "question": "Explain what an AI Agent is with a practical example."
})

print("\nLLM Response:")
print(response)
