from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.repositories.document_repository import (
    DocumentRepository
)

from app.repositories.analysis_repository import (
    AnalysisRepository
)

from app.services.analysis.contract_analyzer import (
    ContractAnalyzer
)

router = APIRouter(
    prefix="/analyzer",
    tags=["Analyzer"]
)


@router.post("/{document_id}")
def analyze_document(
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

    analysis = (
        ContractAnalyzer.analyze(
            document.document_type,
            document.text_content
        )
    )

    AnalysisRepository.create(
        db,
        document.id,
        analysis
    )

    return analysis