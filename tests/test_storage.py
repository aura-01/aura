import pytest
import json
from unittest.mock import patch
from src.storage import load_history, save_history


def test_save_history(tmp_path):
    sample_history = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi! How can I help you?"}
    ]
    file_path = tmp_path / "conversation_history.json"
    
    # Save the sample history to a temporary file
    save_history(sample_history, file_path)
    assert file_path.exists()  # Assert that the file was created

def test_load_history(tmp_path):  
    sample_history = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi! How can I help you?"}
    ]      
    file_path = tmp_path / "conversation_history.json"
    # Save the sample history to a temporary file
    save_history(sample_history, file_path)
    # Load the history back from the temporary file
    loaded_history = load_history(file_path)
    assert loaded_history == sample_history  # Assert that the loaded history matches the original sample history

def test_missing_file(tmp_path):
    file_path = tmp_path / "non_existent_file.json"
    # Test loading from a non-existent file
    result = load_history(file_path)
    assert result == []  # Assert that an empty list is returned for a non-existent file

def test_corrupted_file(tmp_path):
    file_path = tmp_path / "corrupted_file.json"
    # Create a corrupted JSON file
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("{invalid json")
    with pytest.raises(json.JSONDecodeError):
        load_history(file_path)  # This should raise a JSONDecodeError

def test_empty_file(tmp_path):
    file_path = tmp_path / "empty_file.json"
    # Create an empty JSON file
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("")
    with pytest.raises(json.JSONDecodeError):
        load_history(file_path)  # This should raise a JSONDecodeError for an empty file

def test_failed_save_preserves_original_history(tmp_path):
    invalid_history = {
    "messages": {"hello", "world"}
    }  # This is not a valid list of dictionaries
    file_path = tmp_path / "conversation_history.json"
    # Save a valid history first
    valid_history = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi! How can I help you?"}
    ]
    save_history(valid_history, file_path)
    # Attempt to save invalid history and expect an exception
    with pytest.raises(TypeError):
        save_history(invalid_history, file_path)    
    loaded_history = load_history(file_path)
    assert loaded_history == valid_history  # Assert that the original valid history is preserved
    remaining_temp_files = list(tmp_path.glob("temp_history_*.json")) #temporary files created during the failed save attempt should be cleaned up
    assert remaining_temp_files == []

def test_failed_replace_preserves_original_history(tmp_path):
    valid_history = [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hi! How can I help you?"}
    ] # This is a valid list of dictionaries
    file_path = tmp_path / "conversation_history.json"
    # Save a valid history first
    original_history = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi! How can I help you?"}
    ]
    save_history(original_history, file_path)
    with patch("src.storage.os.replace", side_effect=OSError("Simulated replace error")):
        with pytest.raises(OSError):
            save_history(valid_history, file_path)  # This should raise an OSError due to the mocked replace
    loaded_history = load_history(file_path)
    assert loaded_history == original_history  # Assert that the original valid history is preserved
    remaining_temp_files = list(tmp_path.glob("temp_history_*.json"))  # temporary files created during the failed save attempt should be cleaned up
    assert remaining_temp_files == []