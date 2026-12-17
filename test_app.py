
from unittest.mock import patch
from app import get_required_input


def test_valid_input():
    with patch("builtins.input", return_value="Hello AI"):
        result = get_required_input("Enter text: ")

    assert result == "Hello AI"
    print("PASS: Valid input accepted.")


def test_empty_input():
    with patch(
        "builtins.input",
        side_effect=["", "   ", "Valid text"]
    ):
        with patch("builtins.print") as mock_print:
            result = get_required_input("Enter text: ")

    assert result == "Valid text"
    assert mock_print.call_count == 2
    print("PASS: Empty inputs rejected.")


if __name__ == "__main__":
    test_valid_input()
    test_empty_input()

    print("\nALL CLI INPUT TESTS PASSED!")
