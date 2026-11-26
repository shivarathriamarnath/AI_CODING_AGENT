
from app.agents.graph import run_agent

print("Starting AI Coding Agent...")

try:
    result = run_agent(
        "Create a Python calculator program."
    )

    print("\nGENERATED CODE:")
    print(result.get("code"))

    print("\nTEST RESULT:")
    print(result.get("test_result"))

    print("\nDEBUG ATTEMPTS:")
    print(result.get("attempts"))

except Exception as error:
    import traceback

    print("\nACTUAL ERROR:")
    traceback.print_exc()
