from app.services.llm import ask_llm
from app.services.code_utils import strip_code_fences


def fix_code(code: str, error: str) -> str:

    prompt = f"""
    You are an expert Python debugging assistant.

    The following code contains an error.

    CODE:
    {code}

    ERROR:
    {error}

    Fix the error.

    Rules:
    1. Preserve the original functionality.
    2. Correct the error.
    3. Return complete Python code.
    4. Do not include Markdown code fences.
    """

    return strip_code_fences(ask_llm(prompt))