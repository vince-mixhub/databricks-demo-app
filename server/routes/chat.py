import os
from fastapi import APIRouter
from pydantic import BaseModel
from openai import AsyncOpenAI
from ..config import get_oauth_token, get_workspace_host

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat(req: ChatRequest):
    host = get_workspace_host()
    token = get_oauth_token()
    endpoint = os.environ.get("SERVING_ENDPOINT", "databricks-claude-sonnet-4-5")

    client = AsyncOpenAI(api_key=token, base_url=f"{host}/serving-endpoints")
    response = await client.chat.completions.create(
        model=endpoint,
        messages=[{"role": "user", "content": req.message}],
        max_tokens=1024,
    )
    return {"reply": response.choices[0].message.content}

@router.get("/health")
async def health():
    return {"status": "ok"}
