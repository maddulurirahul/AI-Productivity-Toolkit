# AI Productivity Toolkit

A Python-based AI productivity application featuring four reusable workflows for everyday tasks.

## Overview

The AI Productivity Toolkit combines prompt engineering, modular Python development, and Large Language Model integration to simplify common productivity tasks.

## Features

### 1. Text Summarization
- Generate concise summaries.
- Extract important points.
- Preserve the original meaning.

### 2. Professional Email Generation
- Generate professional emails.
- Customize tone and purpose.
- Organize email content.

### 3. Resume Improvement
- Improve resume bullet points.
- Identify relevant job keywords.
- Suggest improvements based on job descriptions.
- Avoid inventing skills or experience.

### 4. Coding and Research Assistance
- Explain programming concepts.
- Assist with coding tasks.
- Support debugging and research.
- Provide structured explanations.

## Technologies Used

- Python
- OpenAI API
- Prompt Engineering
- Modular Python Architecture
- Python-dotenv
- Pydantic

## Project Structure

```text
AI-Productivity-Toolkit/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── modules/
│   ├── prompt_manager.py
│   ├── ai_engine.py
│   ├── workflow.py
│   └── productivity.py
│
├── prompts/
│   ├── summarization.txt
│   ├── email_generator.txt
│   ├── resume_assistant.txt
│   └── coding_research.txt
│
├── examples/
├── evaluation/
│
└── test files
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/maddulurirahul/AI-Productivity-Toolkit
```

### 2. Navigate to the project

```bash
cd AI-Productivity-Toolkit
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your approved API configuration:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=your_available_model_name
```

Keep your API key private. Never upload `.env` to GitHub.

## Run the Application

```bash
python app.py
```

## Application Menu

1. Text Summarization
2. Professional Email Generation
3. Resume Improvement
4. Coding and Research Assistance
5. Exit

## Testing

Run the individual test files:

```bash
python test_prompt_manager.py
python test_error_handling.py
python test_workflow.py
python test_productivity.py
python test_app.py
```

## Architecture

The application follows a modular workflow:

**User Input → Prompt Manager → AI Engine → Generated Response**

The four productivity functions connect to a common workflow engine, making the application reusable and easier to maintain.

## Future Improvements

- Improved prompt evaluation.
- More AI productivity workflows.
- Structured output validation.
- Response quality comparisons.
- Improved error handling.

## Project Status

Developed as a modular Python AI productivity project.

## License

MIT License
