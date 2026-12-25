from google import genai
from app.config import settings

client = genai.Client(api_key = settings.gemini_api_key.get_secret_value())

SYSTEM_PROMPT = (
    "You are an internal company assistant. "
    "Answer clearly and briefly. If you don't know, say so."
)



async def generate_answer(message: str) -> str:
    interaction = await client.aio.interactions.create(
        model = settings.gemini_model,
        system_instruction = SYSTEM_PROMPT,
        input = message,
        store = False,
    )
    return interaction.output_text

