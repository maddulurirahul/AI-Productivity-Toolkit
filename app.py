
from modules.productivity import (
    summarize_text,
    generate_email,
    improve_resume,
    assist_coding_research
)


def get_required_input(message):
    """Ask until the user provides non-empty input."""
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty. Please try again.")


def display_menu():
    print("\n===================================")
    print("       AI PRODUCTIVITY TOOLKIT")
    print("===================================")
    print("1. Text Summarization")
    print("2. Professional Email Generation")
    print("3. Resume Improvement")
    print("4. Coding and Research Assistance")
    print("5. Exit")


def main():

    while True:
        display_menu()

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "5":
            print("\nThank you for using AI Productivity Toolkit!")
            break

        try:
            if choice == "1":
                text = get_required_input(
                    "\nEnter text to summarize: "
                )
                result = summarize_text(text)

            elif choice == "2":
                recipient = get_required_input(
                    "\nEnter recipient: "
                )
                purpose = get_required_input(
                    "Enter email purpose: "
                )
                key_points = get_required_input(
                    "Enter key points: "
                )
                tone = get_required_input(
                    "Enter email tone: "
                )

                result = generate_email(
                    recipient, purpose, key_points, tone
                )

            elif choice == "3":
                resume = get_required_input(
                    "\nEnter resume content: "
                )
                job_title = get_required_input(
                    "Enter target job title: "
                )
                job_description = get_required_input(
                    "Enter job description: "
                )

                result = improve_resume(
                    resume, job_title, job_description
                )

            elif choice == "4":
                task_type = get_required_input(
                    "\nEnter task type: "
                )
                language = get_required_input(
                    "Enter programming language: "
                )
                topic = get_required_input(
                    "Enter topic: "
                )
                context = get_required_input(
                    "Enter additional context: "
                )

                result = assist_coding_research(
                    task_type, language, topic, context
                )

            else:
                print("\nInvalid choice. Please select 1-5.")
                continue

            print("\n========== GENERATED RESULT ==========")
            print(result)
            print("======================================")

        except (ValueError, RuntimeError) as error:
            print(f"\nError: {error}")

        except Exception as error:
            print(f"\nUnexpected error: {error}")


if __name__ == "__main__":
    main()
