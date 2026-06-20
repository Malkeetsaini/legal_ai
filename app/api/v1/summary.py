from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.repositories.document_repository import (
    DocumentRepository
)

from app.services.summary.summary_service import (
    SummaryService
)

router = APIRouter(
    prefix="/summary",
    tags=["Summary"]
)


@router.post("/{document_id}")
def generate_summary(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = (
        DocumentRepository.get_by_id(
            db,
            document_id
        )
    )

    if not document:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if not document.text_content:

        raise HTTPException(
            status_code=400,
            detail="Extract text first"
        )

    summary = (
        SummaryService.generate_summary(
            document.document_type,
            document.text_content
        )
    )

    DocumentRepository.update_summary(
        db,
        document,
        summary
    )

    return {
        "summary": summary
    }