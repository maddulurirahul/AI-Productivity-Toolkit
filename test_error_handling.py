
from modules.prompt_manager import (
    build_prompt,
    load_prompt,
    PROMPT_TEMPLATES
)


def test_invalid_template():
    try:
        load_prompt("invalid_template")
    except ValueError as error:
        print("PASS: Invalid template handled.")
        print(error)


def test_missing_input():
    try:
        build_prompt("summarization")
    except ValueError as error:
        print("PASS: Missing input handled.")
        print(error)


def test_missing_file():
    original_file = PROMPT_TEMPLATES["summarization"]

    try:
        PROMPT_TEMPLATES["summarization"] = "missing_file.txt"
        load_prompt("summarization")

    except FileNotFoundError as error:
        print("PASS: Missing file handled.")
        print(error)

    finally:
        PROMPT_TEMPLATES["summarization"] = original_file


if __name__ == "__main__":
    test_invalid_template()
    test_missing_input()
    test_missing_file()

    print("\nALL ERROR HANDLING TESTS COMPLETED!")
