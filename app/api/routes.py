
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.graph import run_agent
from app.tools.file_tools import save_python_code

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


@router.post("/api/chat")
async def chat(request: ChatRequest):

    try:
        if not request.message.strip():
            raise HTTPException(
                status_code=400,
                detail="Message is empty"
            )

        # Run the AI coding agent
        result = run_agent(request.message)

        # Debug output
        print("UI AGENT RESULT:", result)
        print("UI TEST RESULT:", result.get("test_result"))

        code = result.get("code", "")
        test_result = result.get("test_result", {})

        # Check syntax result
        if not test_result.get("success", False):
            return {
                "response": (
                    "Code generated, but syntax check failed:\n"
                    + str(test_result.get("message", "Unknown error"))
                ),
                "success": False
            }

        # Save generated Python code
        file_path = save_python_code(code)

        return {
            "response": "Code generated successfully!",
            "code": code,
            "success": True,
            "file_path": file_path
        }

    except HTTPException:
        raise

    except Exception as e:
        print("CODING AGENT ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
