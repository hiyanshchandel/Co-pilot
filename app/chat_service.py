from google import genai

from app.config import settings
from app.documents import load_documents
from app.models import Message

client = genai.Client(api_key=settings.gemini_api_key.get_secret_value())

SYSTEM_PROMPT = (
    "You are an internal company assistant. "
    "Answer only from the documents provided. "
    "Name the document you used. "
    "If the answer is not in the documents, say you don't know."
)

DOCUMENTS = load_documents()

STEP_TYPES = {"user": "user_input", "assistant": "model_output"}


def to_step(role: str, text: str) -> dict:
    return {"type": STEP_TYPES[role], "content": [{"type": "text", "text": text}]}


async def generate_answer(history: list[Message], question: str) -> str:
    steps = [to_step(message.role, message.content) for message in history]
    steps.append(to_step("user", question))

    interaction = await client.aio.interactions.create(
        model=settings.gemini_model,
        system_instruction=f"{SYSTEM_PROMPT}\n\n{DOCUMENTS}",
        input=steps,
        store=False,
    )
    return interaction.output_text
