
def greet_user():
    print("=======================================")
    print("          AURA AI ASSISTANT")
    print("=======================================")

    print("Aura: Hello! I am Aura.")
    print("Aura: What should I call you?")

    name = input("You: ").strip()

    while not name:
        print("Aura: Please enter your name.")
        name = input("You: ").strip()

    print(f"Aura: Nice to meet you, {name}!")
    return name


def get_response(user_input, user_name):
    user_input = user_input.strip().lower()

    if user_input in ("hello", "hi"):
        return f"Hello {user_name}! How can I help you?"

    elif user_input == "how are you?":
        return "I'm functioning perfectly!"

    elif user_input == "help":
        return (
            "Here are some things you can ask me:\n"
            "- hello or hi to greet me\n"
            "- how are you? to ask about my well-being\n"
            "- help to see available commands\n"
            "- exit or quit to end the conversation"
        )

    else:
        return "I'm not sure about your question. Please ask something else."


def run_aura():
    user_name = greet_user()

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print("Aura: Please say something.")
            continue

        if user_input.lower() in ("exit", "quit"):
            print(f"Aura: Goodbye, {user_name}! See you again.")
            break

        response = get_response(user_input, user_name)
        print("Aura:", response)


if __name__ == "__main__":
    run_aura()
