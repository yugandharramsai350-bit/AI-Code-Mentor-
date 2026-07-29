import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
LOCAL_LLM = os.getenv("LOCAL_LLM", "")


def get_openai_headers():
    return {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }


def generate_ai_response(prompt: str):
    if LOCAL_LLM:
        return {
            "content": f"[Local LLM placeholder] Explanation for prompt: {prompt}"
        }

    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=prompt,
        max_output_tokens=800,
    )
    return {"content": response.output[0].content[0].text}


def explain_code_prompt(code: str, language: str):
    return (
        f"Explain the following {language} code with overall purpose, line-by-line explanation, "
        "time complexity, space complexity, and possible improvements.\n\n" + code
    )


def find_bugs_prompt(code: str, language: str):
    return (
        f"Analyze this {language} code for errors, warnings, security issues, logic mistakes, and best practices. "
        "Return the corrected code and a concise report of changes.\n\n" + code
    )


def generate_code_prompt(prompt: str):
    return f"Generate code for the following request, include implementation and explanation: {prompt}"


def generate_quiz_prompt(language: str, difficulty: str, num_questions: int):
    return (
        f"Create {num_questions} multiple choice questions in {language} at {difficulty} difficulty. "
        "Include correct answers and brief explanations."
    )
