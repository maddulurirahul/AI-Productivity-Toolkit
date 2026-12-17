
from modules.prompt_manager import build_prompt


def test_summarization():
    prompt = build_prompt(
        "summarization",
        input_text="Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    )
    print("\n1. SUMMARIZATION PROMPT")
    print(prompt)


def test_email():
    prompt = build_prompt(
        "email",
        recipient="Project Manager",
        purpose="Request a project deadline extension",
        key_points="Need two additional days for testing",
        tone="Professional"
    )
    print("\n2. EMAIL GENERATION PROMPT")
    print(prompt)


def test_resume():
    prompt = build_prompt(
        "resume",
        resume_content="Created a student management system using Python and MySQL.",
        job_title="Junior Python Developer",
        job_description="Python, SQL, database management and problem-solving."
    )
    print("\n3. RESUME IMPROVEMENT PROMPT")
    print(prompt)


def test_coding_research():
    prompt = build_prompt(
        "coding_research",
        task_type="Code Explanation",
        programming_language="Python",
        topic="Python virtual environments",
        context="Explain in simple language with an example."
    )
    print("\n4. CODING AND RESEARCH PROMPT")
    print(prompt)


if __name__ == "__main__":
    test_summarization()
    test_email()
    test_resume()
    test_coding_research()

    print("\nALL FOUR PROMPTS GENERATED SUCCESSFULLY!")
