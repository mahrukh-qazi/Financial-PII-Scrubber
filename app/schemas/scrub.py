from pydantic import BaseModel
from uuid import UUID


class ScrubResponse(BaseModel):
    document_id: UUID
    message: str