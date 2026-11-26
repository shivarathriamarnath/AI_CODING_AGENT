from app.services.llm import ask_llm


def create_plan(user_request: str) -> str:

    prompt = f"""
    You are an expert software project planner.

    Understand the user's requirement.

    Create a clear development plan.

    Include:
    1. Project requirements
    2. Required features
    3. Files needed
    4. Implementation steps
    5. Testing steps

    User requirement:
    {user_request}

    Return a simple numbered plan.
    """

    return ask_llm(prompt)