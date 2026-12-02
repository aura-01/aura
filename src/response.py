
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
