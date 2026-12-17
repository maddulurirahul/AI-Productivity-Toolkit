
from modules.workflow import run_workflow


def summarize_text(input_text):
    return run_workflow(
        "summarization",
        input_text=input_text
    )


def generate_email(recipient, purpose, key_points, tone):
    return run_workflow(
        "email",
        recipient=recipient,
        purpose=purpose,
        key_points=key_points,
        tone=tone
    )


def improve_resume(resume_content, job_title, job_description):
    return run_workflow(
        "resume",
        resume_content=resume_content,
        job_title=job_title,
        job_description=job_description
    )


def assist_coding_research(
    task_type,
    programming_language,
    topic,
    context
):
    return run_workflow(
        "coding_research",
        task_type=task_type,
        programming_language=programming_language,
        topic=topic,
        context=context
    )
