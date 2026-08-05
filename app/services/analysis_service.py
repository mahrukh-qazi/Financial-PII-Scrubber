from app.database.database import SessionLocal
from app.models.document import Document
from app.models.analysis import Analysis

from app.services.groq_service import analyze_document


def analyze_saved_document(document_id):

    db = SessionLocal()

    try:
        document = (
            db.query(Document)
            .filter(Document.id == document_id)
            .first()
        )

        if document is None:
            return None

        ai_result = analyze_document(document.scrubbed_text)

        analysis = Analysis(
            document_id=document.id,
            result={
                "analysis": ai_result
            },
            model_used="llama-3.3-70b-versatile"
        )

        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        return analysis

    finally:
        db.close()