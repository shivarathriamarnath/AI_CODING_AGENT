import subprocess

from app.tools.file_tools import get_project_path


def git_status(project_name: str):

    project_path = get_project_path(project_name)

    result = subprocess.run(
        ["git", "status", "--short"],
        cwd=str(project_path),
        capture_output=True,
        text=True,
        timeout=10
    )

    return result.stdout if result.returncode == 0 else result.stderr


def git_diff(project_name: str):

    project_path = get_project_path(project_name)

    result = subprocess.run(
        ["git", "diff", "--"],
        cwd=str(project_path),
        capture_output=True,
        text=True,
        timeout=10
    )

    return result.stdout if result.returncode == 0 else result.stderr