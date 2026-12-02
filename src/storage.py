import json
import os
import tempfile

def load_history(temp_file_path = "data/conversation_history.json"):
    try:
        with open(temp_file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Aura: No conversation history found. Starting a new conversation.")
        return []
    except json.JSONDecodeError as error:
        print("Aura: Your conversation history file is corrupted.")
        print(f"Aura: Error details: {error}")
        raise


def save_history(history, temp_file_path="data/conversation_history.json"):
    destination_dir = os.path.dirname(temp_file_path) or "."

    temp_file_name = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False,
            dir=destination_dir,
            prefix="temp_history_",
            suffix=".json"
        ) as temp_file:

            temp_file_name = temp_file.name

            json.dump(
                history,
                temp_file,
                ensure_ascii=False,
                indent=4
            )

        # Replace the original only after writing succeeds
        os.replace(temp_file_name, temp_file_path)

    except Exception as error:
        # Clean up the temporary file if it still exists
        if temp_file_name and os.path.exists(temp_file_name):
            os.remove(temp_file_name)

        print("Aura: Failed to save conversation history.")
        print(f"Aura: Error details: {error}")

        raise
