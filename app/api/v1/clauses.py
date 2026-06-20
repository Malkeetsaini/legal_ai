from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.repositories.document_repository import (
    DocumentRepository
)

from app.repositories.clause_repository import (
    ClauseRepository
)

from app.services.clauses.clause_extraction_service import (
    ClauseExtractionService
)

router = APIRouter(
    prefix="/clauses",
    tags=["Clauses"]
)


@router.post("/extract/{document_id}")
def extract_clauses(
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
            404,
            "Document not found"
        )

    clauses = (
        ClauseExtractionService.extract(
            document.document_type,
            document.text_content
        )
    )

    for clause_type, clause_text in clauses.items():

        ClauseRepository.create(
            db=db,
            document_id=document.id,
            clause_type=clause_type,
            clause_text=clause_text
        )

    return clauses


@router.get("/{document_id}")
def get_clauses(
    document_id: int,
    db: Session = Depends(get_db)
):

    clauses = (
        ClauseRepository.get_by_document(
            db,
            document_id
        )
    )

    return [
        {
            "type": c.clause_type,
            "text": c.clause_text
        }
        for c in clauses
    ]