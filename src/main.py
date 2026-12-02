from src.storage import load_history, save_history
from src.response import get_response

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




def run_aura():
    user_name = greet_user()
    conversation_history = load_history()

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
        save_history(conversation_history)  # Save conversation history to JSON file


if __name__ == "__main__":
    run_aura()
