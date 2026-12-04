from app.graph import agent


def main():

    print("\n================================")
    print("       WEATHER AI AGENT")
    print("================================")

    print("Ask me weather-related questions.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        if not question:
            continue

        try:

            result = agent.invoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            answer = result["messages"][-1].content

            print("\nAgent:", answer)
            print("\n--------------------------------")

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()