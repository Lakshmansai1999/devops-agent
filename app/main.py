from app.agent import DevOpsAgent

agent = DevOpsAgent()

print("===================================")
print(" DevOps AI Agent")
print(" Type 'exit' to quit")
print("===================================")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    answer = agent.chat(user_input)

    print("\nAgent:")
    print(answer)
