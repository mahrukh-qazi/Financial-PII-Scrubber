from fastapi import APIRouter
from pydantic import BaseModel

from app.services.scrub_service import process_folder

router = APIRouter()


class FolderRequest(BaseModel):
    folder_path: str


@router.post("/scrub")
def scrub(request: FolderRequest):

    document = process_folder(request.folder_path)

    return {
        "message": "Folder scrubbed successfully.",
        "document_id": str(document.id)
    }