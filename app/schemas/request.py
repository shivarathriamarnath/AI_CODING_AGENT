from pydantic import BaseModel, Field


class CodingRequest(BaseModel):

    project_name: str = Field(
        min_length=1,
        max_length=50,
        pattern=r"^[a-zA-Z0-9_]+$"
    )

    prompt: str = Field(
        min_length=5,
        max_length=5000
    )


class RunRequest(BaseModel):

    project_name: str

    filename: str

    confirm_execution: bool = False


class ChatRequest(BaseModel):

    session_id: str

    message: str