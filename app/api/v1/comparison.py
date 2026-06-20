from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.comparison import (
    CompareRequest
)

from app.repositories.document_repository import (
    DocumentRepository
)

from app.repositories.comparison_repository import (
    ComparisonRepository
)

from app.services.comparison.comparison_service import (
    ComparisonService
)

router = APIRouter(
    prefix="/compare",
    tags=["Comparison"]
)


@router.post("")
def compare_documents(
    request: CompareRequest,
    db: Session = Depends(get_db)
):

    doc1 = (
        DocumentRepository.get_by_id(
            db,
            request.doc1
        )
    )

    doc2 = (
        DocumentRepository.get_by_id(
            db,
            request.doc2
        )
    )

    result = (
        ComparisonService.compare(
            doc1.text_content,
            doc2.text_content
        )
    )

    ComparisonRepository.create(
        db,
        doc1.id,
        doc2.id,
        result
    )

    return result