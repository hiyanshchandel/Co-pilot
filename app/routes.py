from fastapi import APIRouter

from app.schemas import ChatResponse, ChatRequest
from app.chat_service import generate_answer


router = APIRouter()

@router.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    answer = await generate_answer(request.message)
    return ChatResponse(answer=answer)