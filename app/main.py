from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from .config import active_provider
from .llm import chat, chat_stream

app = FastAPI(title="ai-app-dev", version="0.1.0")


class ChatIn(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    system: str = "你是一个简洁、准确的中文助手。"


@app.get("/health")
def health():
    return {"status": "ok", "provider": active_provider()}


@app.post("/chat")
def chat_endpoint(body: ChatIn):
    return {"reply": chat(body.prompt, body.system), "provider": active_provider()}


@app.post("/chat/stream")
def chat_stream_endpoint(body: ChatIn):
    def gen():
        for piece in chat_stream(body.prompt, body.system):
            yield piece

    return StreamingResponse(gen(), media_type="text/plain; charset=utf-8")
