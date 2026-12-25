from google import genai
from app.config import settings
from app.documents import load_documents

client = genai.Client(api_key = settings.gemini_api_key.get_secret_value())

SYSTEM_PROMPT = (
    "You are an internal company assistant. "
    "Answer only from the documents provided. "
    "Name the document you used. "
    "If the answer is not in the documents, say you don't know."
)

DOCUMENTS = load_documents()

async def generate_answer(message: str) -> str:
    interaction = await client.aio.interactions.create(
        model = settings.gemini_model,
        system_instruction = SYSTEM_PROMPT,
        input = f"{DOCUMENTS}\n\nQuestion: {message}",
        store = False,
    )
    return interaction.output_text

