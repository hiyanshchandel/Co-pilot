import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Conversation, Message

MAX_HISTORY = 20


async def load_history(session: AsyncSession, conversation_id: uuid.UUID) -> list[Message]:
    result = await session.scalars(
        select(Message)
        .where(Message.conversation_id == conversation_id)
        .order_by(Message.id.desc())
        .limit(MAX_HISTORY)
    )
    return list(reversed(result.all()))


async def save_turn(
    session: AsyncSession, conversation: Conversation, question: str, answer: str
) -> None:
    session.add(conversation)
    await session.flush()
    session.add_all(
        [
            Message(conversation_id=conversation.id, role="user", content=question),
            Message(conversation_id=conversation.id, role="assistant", content=answer),
        ]
    )
    await session.commit()
