import subprocess

from app.tools.file_tools import get_project_path


def get_terminal_status(project_name: str):

    project_path = get_project_path(project_name)

    result = subprocess.run(
        ["git", "status", "--short"],
        cwd=str(project_path),
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode != 0:
        return {
            "success": False,
            "error": result.stderr
        }

    return {
        "success": True,
        "output": result.stdout
    }