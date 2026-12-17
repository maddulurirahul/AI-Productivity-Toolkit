
from modules.prompt_manager import build_prompt
from modules.ai_engine import generate_response


def run_workflow(template_name, **kwargs):
    """
    Execute an AI productivity workflow.
    """

    # Build the complete prompt
    prompt = build_prompt(template_name, **kwargs)

    # Generate AI response
    response = generate_response(prompt)

    return response
