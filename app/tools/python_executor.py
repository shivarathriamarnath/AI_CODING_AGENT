import os
import subprocess
import sys

from pathlib import Path

from app.tools.file_tools import get_project_path


def execute_python(
    project_name: str,
    filename: str
):

    if os.getenv("ALLOW_LOCAL_CODE_EXECUTION") != "true":
        return {
            "success": False,
            "output": "Execution disabled. Enable it explicitly after reviewing the code."
        }

    if Path(filename).name != filename or not filename.endswith(".py"):
        raise ValueError("Only Python files are allowed")

    project_path = get_project_path(project_name)

    file_path = project_path / filename

    if not file_path.is_file():
        raise FileNotFoundError(filename)

    try:

        result = subprocess.run(
            [
                sys.executable,
                "-I",
                str(file_path)
            ],
            cwd=str(project_path),
            capture_output=True,
            text=True,
            timeout=10
        )

        return {
            "success": result.returncode == 0,
            "output": result.stdout,
            "error": result.stderr,
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired:

        return {
            "success": False,
            "error": "Execution timed out after 10 seconds."
        }