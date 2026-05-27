from fastapi import APIRouter

from app.schemas.chat_schema import (
    ChatRequest,
    ChatResponse
)

from app.core.dependencies import (
    rag_service,
    chat_memory_service
)

router = APIRouter()


@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(
    request: ChatRequest
) -> ChatResponse:

    previous_messages = (
        chat_memory_service.get_messages(
            request.session_id
        )
    )

    answer = rag_service.generate_answer(
        query=request.message,
        history=previous_messages
    )

    chat_memory_service.save_message(
        request.session_id,
        "user",
        request.message
    )

    chat_memory_service.save_message(
        request.session_id,
        "assistant",
        answer
    )

    return ChatResponse(
        question=request.message,
        answer=answer
    )