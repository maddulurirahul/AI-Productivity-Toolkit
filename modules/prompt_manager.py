
from pathlib import Path
import re


# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate prompt templates
PROMPTS_DIR = BASE_DIR / "prompts"


# Available prompt templates
PROMPT_TEMPLATES = {
    "summarization": "summarization.txt",
    "email": "email_generator.txt",
    "resume": "resume_assistant.txt",
    "coding_research": "coding_research.txt"
}


def load_prompt(template_name):
    """Load a prompt template from the prompts folder."""

    if template_name not in PROMPT_TEMPLATES:
        raise ValueError(
            f"Invalid template name: {template_name}"
        )

    file_name = PROMPT_TEMPLATES[template_name]
    file_path = PROMPTS_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {file_path}"
        )

    return file_path.read_text(encoding="utf-8")


def build_prompt(template_name, **kwargs):
    """Replace template placeholders with user inputs."""

    template = load_prompt(template_name)

    placeholders = re.findall(
        r"\{\{(\w+)\}\}", template
    )

    missing = set(placeholders) - set(kwargs)

    if missing:
        raise ValueError(
            f"Missing inputs: {', '.join(sorted(missing))}"
        )

    def replace_placeholder(match):
        key = match.group(1)
        return str(kwargs[key])

    prompt = re.sub(
        r"\{\{(\w+)\}\}",
        replace_placeholder,
        template
    )

    return prompt
