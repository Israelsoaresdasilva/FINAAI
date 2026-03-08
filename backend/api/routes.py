#onde fica login status analise 
# api/routes.py

from fastapi import APIRouter
from services.ai.engine import process_message

router = APIRouter()


@router.post("/chat")
def chat(message: dict):

    user_message = message.get("message")

    result = process_message(user_message)

    return result