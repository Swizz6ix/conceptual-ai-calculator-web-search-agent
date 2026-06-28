from agent import agent as agent

while True:
    user_input = input("Enter your query (or 'quit' to exit): ")
    if user_input.lower() == "quit":
        break
    result = agent(user_input)
    print(result)