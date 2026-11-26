
from app.services.llm import ask_llm
from app.services.code_utils import strip_code_fences


def generate_code(user_request: str, plan: str = "") -> str:

    prompt = f"""
You are an expert Python developer.

Create a complete working Python program.

USER REQUEST:
{user_request}

PLAN:
{plan}

IMPORTANT RULES:
1. Return only Python source code.
2. Do not use Markdown code fences.
3. Do not include explanations.
4. Use correct Python indentation.
5. Include all required imports.
6. Write complete functions.
7. Make the code beginner-friendly.
"""

    response = ask_llm(prompt)

    if not response:
        raise ValueError("AI returned empty code.")

    return strip_code_fences(response).strip()
