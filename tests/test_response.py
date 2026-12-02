import pytest
from src.response import get_response

@pytest.mark.parametrize("user_input, expected_response", [
    ("hello", "Hello Alice! How can I help you?"),
    (" hi ", "Hello Alice! How can I help you?"),
    ("HELLO", "Hello Alice! How can I help you?")
])

def test_greeting(user_input, expected_response):
    user_name = "Alice"
    
    # Test greeting
    assert get_response(user_input, user_name) == expected_response

def test_wellbeing():
    user_name = "Alice"
    # Test well-being inquiry
    assert get_response("how are you?", user_name) == "I'm functioning perfectly!"
    
def test_help_command():
    user_name = "Alice"
    # Test help command
    expected_help_response = (
        "Here are some things you can ask me:\n"
        "- hello or hi to greet me\n"
        "- how are you? to ask about my well-being\n"
        "- help to see available commands\n"
        "- exit or quit to end the conversation"
    )
    assert get_response("help", user_name) == expected_help_response
    
def test_unrecognized_input():
    user_name = "Alice"
    assert get_response("unknown command", user_name) == "I'm not sure about your question. Please ask something else."
    