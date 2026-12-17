
from modules.ai_engine import generate_response

try:
    result = generate_response(
        "Explain Artificial Intelligence in two sentences."
    )

    print("\nAI RESPONSE:")
    print(result)

except ValueError as error:
    print("CONFIGURATION:", error)

except RuntimeError as error:
    print("API ERROR:", error)
