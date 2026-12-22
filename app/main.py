from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI(title="Enterprise Copilot")

@app.get("/health")
async def health():
    return {"status": "ok"}

class ChatRequest(BaseModel):
    message: str = Field(min_length = 1, max_length = 4000)

class ChatResponse(BaseModel) : 
    answer: str

@app.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(answer=f" you asked : {request.message}")
