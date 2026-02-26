from fastapi import FastAPI, WebSocket
from pydantic import BaseModel
import os

app = FastAPI()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")

class ChatRequest(BaseModel):
    message: str
    conversation_id: str
    context: dict

@app.post("/chat")
def chat(req: ChatRequest):
    # Simple rule-based responses
    responses = {
        "hello": "Hello! How can I help you today?",
        "pricing": "We have packages starting at $500/month. Would you like more details?",
        "services": "We offer web development, SEO, and AI automation services.",
        "contact": "You can reach us at hello@wembassy.com or call (812) 250-4203."
    }
    
    for key, value in responses.items():
        if key in req.message.lower():
            return {"response": value, "conversation_id": req.conversation_id}
    
    return {
        "response": "I'm here to help with Wembassy services. What can I do for you?",
        "conversation_id": req.conversation_id
    }

@app.websocket("/chat/ws")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Echo: {data}")