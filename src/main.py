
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

    conversation_history = []  # To store the conversation history

    while True:
        user_input = input("You: ").strip().lower()  # Input normalization

        if not user_input:
            print("Aura: Please say something.")
            continue
        
        elif user_input in ("exit", "quit"):
            print(f"Aura: Goodbye, {user_name}! See you again.")
            break
        
        elif user_input == 'history':
            if not conversation_history:
                print("Aura: No conversation history available.")
            else:
                print("Conversation History:")
                for entry in conversation_history:
                    role = entry["role"]
                    content = entry["content"]
                    speaker = "You" if role == "user" else "Aura"
                    print(f"{speaker}: {content}")
            continue
        
        conversation_history.append({"role": "user", "content": user_input})  # Store user input in history

        response = get_response(user_input, user_name)
        conversation_history.append({"role": "assistant", "content": response})  # Store assistant's response in history
        print("Aura:", response)


if __name__ == "__main__":
    run_aura()
