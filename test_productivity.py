
from modules.productivity import (
    summarize_text,
    generate_email,
    improve_resume,
    assist_coding_research
)

from unittest.mock import patch


# Replace the actual AI call with a test response.
@patch("modules.workflow.generate_response")
def test_all_workflows(mock_ai):

    mock_ai.return_value = "Test AI response"

    # 1. Summarization
    result = summarize_text(
        "Artificial Intelligence helps machines perform tasks."
    )
    print("Summarization:", result)

    # 2. Email generation
    result = generate_email(
        "Project Manager",
        "Request deadline extension",
        "Need two additional days",
        "Professional"
    )
    print("Email:", result)

    # 3. Resume improvement
    result = improve_resume(
        "Created a Python student management system.",
        "Junior Python Developer",
        "Python, SQL and problem-solving."
    )
    print("Resume:", result)

    # 4. Coding and research
    result = assist_coding_research(
        "Code Explanation",
        "Python",
        "Virtual environments",
        "Explain simply with an example."
    )
    print("Coding/Research:", result)

    assert mock_ai.call_count == 4

    print("\nALL FOUR WORKFLOWS PASSED!")


if __name__ == "__main__":
    test_all_workflows()
