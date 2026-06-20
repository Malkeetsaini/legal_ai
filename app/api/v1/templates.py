from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.template import (
    GenerateTemplateRequest
)

from app.repositories.document_repository import (
    DocumentRepository
)

from app.repositories.template_repository import (
    TemplateRepository
)

from app.repositories.entity_repository import (
    EntityRepository
)

from app.services.templates.estamp_generator import (
    EStampGenerator
)

router = APIRouter(
    prefix="/templates",
    tags=["Templates"]
)


@router.post("/generate")
def generate_template(
    request: GenerateTemplateRequest,
    db: Session = Depends(get_db)
):

    document = (
        DocumentRepository.get_by_id(
            db,
            request.document_id
        )
    )

    if not document:
        raise HTTPException(
            404,
            "Document not found"
        )

    template = (
        TemplateRepository.get_by_id(
            db,
            request.template_id
        )
    )

    if not template:
        raise HTTPException(
            404,
            "Template not found"
        )

    entities = (
        EntityRepository.get_by_document(
            db,
            request.document_id
        )
    )

    if not entities:
        raise HTTPException(
            400,
            "Extract entities first"
        )

    pdf_path = (
        EStampGenerator.generate(
            template.template_file,
            entities.extracted_data
        )
    )

    return {
        "pdf_path": pdf_path
    }