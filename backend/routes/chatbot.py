# Chatbot routes
from fastapi import APIRouter
from backend.schemas import ChatRequest, ChatResponse
from backend.ai.chatbot_ai import get_chatbot_response

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

@router.post("/ask", response_model=ChatResponse)
def ask_chatbot(request: ChatRequest):
    """Process a citizen query and return AI response."""
    reply, suggestions = get_chatbot_response(request.message)
    return ChatResponse(reply=reply, suggestions=suggestions)
