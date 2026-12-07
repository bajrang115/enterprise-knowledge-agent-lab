from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Enterprise Knowledge Assistant API",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    citations: list[str]


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "knowledge-api"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    return ChatResponse(
        answer=f"Received your question: {request.message}",
        citations=[],
    )