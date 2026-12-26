from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.chat_service import generate_answer
from app.conversations import load_history, save_turn
from app.database import get_session
from app.models import Conversation
from app.schemas import ChatRequest, ChatResponse

router = APIRouter()

SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.post("/chat")
async def chat(request: ChatRequest, session: SessionDep) -> ChatResponse:
    if request.conversation_id is None:
        conversation = Conversation()
        history = []
    else:
        conversation = await session.get(Conversation, request.conversation_id)
        if conversation is None:
            raise HTTPException(status_code=404, detail="Conversation not found")
        history = await load_history(session, conversation.id)
        await session.commit()

    answer = await generate_answer(history, request.message)
    await save_turn(session, conversation, request.message, answer)
    return ChatResponse(answer=answer, conversation_id=conversation.id)
