from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from models.schemas import ChatRequest, ChatResponse
from services.ai_service import answer_question

router = APIRouter(prefix="/chatbot", tags=["AI Assistant"])


@router.post("", response_model=ChatResponse)
def chat(payload: ChatRequest, db: Session = Depends(get_db)):
    return answer_question(db, payload.message)
