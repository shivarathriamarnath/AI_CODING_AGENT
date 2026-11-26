def strip_code_fences(code: str) -> str:
    """Remove ```python ... ``` fences if the model adds them."""
    code = code.strip()

    if code.startswith("```"):
        lines = code.splitlines()
        lines = lines[1:]  # drop opening fence (``` or ```python)
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        code = "\n".join(lines)

    return code.strip()
