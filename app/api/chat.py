from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.chat import ChatRequest
from app.services.chat_service import chat_with_document

router = APIRouter()


@router.post("/chat/{document_id}")
def chat(
    document_id: UUID,
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    answer = chat_with_document(
        db=db,
        document_id=document_id,
        user_message=request.message
    )

    return {
        "answer": answer
    }