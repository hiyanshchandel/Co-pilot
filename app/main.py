from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.routes import router

app = FastAPI(title="Enterprise Copilot")
app.include_router(router)

@app.get("/health")
async def health():
    return {"status": "ok"}
