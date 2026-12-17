
import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError


# Load environment configuration
load_dotenv()

MODEL_NAME = os.getenv("OPENAI_MODEL")


def generate_response(prompt):
    """Send a prompt to the configured AI model."""

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is not configured."
        )

    if not MODEL_NAME:
        raise ValueError(
            "OPENAI_MODEL is not configured."
        )

    try:
        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model=MODEL_NAME,
            input=prompt
        )

        return response.output_text

    except OpenAIError as error:
        raise RuntimeError(
            f"AI generation failed: {error}"
        ) from error
