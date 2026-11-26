
import ast
import re


def check_code(code: str) -> dict:
    if not code or not code.strip():
        return {
            "success": False,
            "message": "AI returned empty code.",
            "code": ""
        }

    code = code.strip()

    # Remove Markdown code fences
    code = re.sub(
        r"^\s*```(?:python)?\s*",
        "",
        code,
        flags=re.IGNORECASE
    )
    code = re.sub(r"\s*```\s*$", "", code)

    code = code.strip()

    try:
        # Check the complete Python code
        ast.parse(code)

        return {
            "success": True,
            "message": "Python syntax is valid.",
            "code": code
        }

    except SyntaxError as error:
        return {
            "success": False,
            "message": (
                f"Syntax error at line {error.lineno}: {error.msg}"
            ),
            "code": code
        }
