
from modules.prompt_manager import build_prompt


def test_workflow_integration():

    prompt = build_prompt(
        "summarization",
        input_text="Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    )

    assert "Artificial Intelligence" in prompt
    assert "{{input_text}}" not in prompt

    print("PASS: Prompt Manager integration working.")
    print("PASS: Input placeholder replaced.")
    print("\nWORKFLOW INTEGRATION TEST COMPLETED!")


if __name__ == "__main__":
    test_workflow_integration()
