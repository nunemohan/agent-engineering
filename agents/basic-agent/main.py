
from app.graph import agent_graph


def main():

    print("\n====================================")
    print("          BASIC AI AGENT")
    print("====================================")

    print("Ask me anything about software engineering.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        # Exit condition
        if question.lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        # Validate input
        if not question:
            print("Please enter a valid question.")
            continue

        try:

            # Invoke LangGraph
            result = agent_graph.invoke({
                "question": question,
                "answer": ""
            })

            # Display response
            print("\nAgent:", result["answer"])
            print("\n------------------------------------\n")

        except Exception as error:

            print(f"\nError occurred: {error}\n")


if __name__ == "__main__":
    main()
