from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.services.analysis_service import analyze_saved_document

router = APIRouter()


@router.post("/analyze/{document_id}")
def analyze(document_id: UUID):

    analysis = analyze_saved_document(document_id)

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return {
        "message": "Analysis completed successfully.",
        "analysis_id": str(analysis.id),
        "result": analysis.result
    }