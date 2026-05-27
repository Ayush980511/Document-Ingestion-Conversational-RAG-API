from pydantic import BaseModel


class ChatRequest(BaseModel):

    session_id: str

    message: str


class ChatResponse(BaseModel):

    question: str

    answer: str