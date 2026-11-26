from app.agents.graph import run_agent
from app.tools.file_tools import save_python_code

result = run_agent("Create a Python calculator.")

if result["test_result"]["success"]:
    path = save_python_code(result["code"])
    print("SUCCESS! File saved:", path)
else:
    print("Code validation failed:", result["test_result"])