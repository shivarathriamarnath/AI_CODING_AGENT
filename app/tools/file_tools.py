
from pathlib import Path

OUTPUT_DIR = Path("workspace/generated_projects")


def save_python_code(code: str, filename: str = "generated_code.py"):

    if not filename.endswith(".py") or Path(filename).name != filename:
        raise ValueError("Invalid Python filename")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    file_path = OUTPUT_DIR / filename

    file_path.write_text(code, encoding="utf-8")

    return str(file_path.resolve())
