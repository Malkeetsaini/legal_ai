from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.core.dependencies import (
    get_current_user
)

from app.services.document.file_service import (
    FileService
)

from app.services.document.upload_service import (
    UploadService
)

from app.repositories.document_repository import (
    DocumentRepository
)

from app.services.document.extraction_service import (
    ExtractionService
)

from app.services.classification.classification_service import (
    ClassificationService
)

from app.services.extraction.entity_extractor import (
    EntityExtractor
)

from app.repositories.entity_repository import (
    EntityRepository
)

from app.rag.indexing_service import IndexingService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):

    filename, filepath, size = (
        await FileService.save_file(
            file
        )
    )

    document = (
        UploadService.create_document(
            db=db,
            user_id=current_user["id"],
            filename=filename,
            original_filename=file.filename,
            filepath=filepath,
            file_size=size,
            content_type=file.content_type
        )
    )

    return {
        "document_id": document.id,
        "filename": document.filename
    }


@router.get("")
def get_documents(
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):

    return (
        DocumentRepository.get_all(
            db,
            current_user["id"]
        )
    )


@router.get("/{document_id}")
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    return (
        DocumentRepository.get_by_id(
            db,
            document_id
        )
    )


@router.post(
    "/{document_id}/extract-text"
)
def extract_text(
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

    text, pages = (
        ExtractionService.process_document(
            document.file_path
        )
    )

    DocumentRepository.update_text(
        db,
        document,
        text,
        pages
    )

    IndexingService.index_document(
        document.id,
        text
    )

    return {
        "message":
        "Text extracted successfully",

        "pages": pages,

        "characters":
        len(text)
    }



@router.get(
    "/{document_id}/text"
)
def get_document_text(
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

    return {
        "document_id": document.id,
        "text": document.text_content
    }



@router.post(
    "/classify/{document_id}"
)
def classify_document(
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

    result = (
        ClassificationService
        .classify_document(
            document.text_content
        )
    )

    DocumentRepository.update_document_type(
        db,
        document,
        result["type"]
    )

    return result


@router.post(
    "/extract/{document_id}"
)
def extract_entities(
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

    if not document.document_type:

        raise HTTPException(
            status_code=400,
            detail="Classify document first"
        )

    extracted_data = (
        EntityExtractor.extract_entities(
            document.document_type,
            document.text_content
        )
    )

    EntityRepository.create(
        db=db,
        document_id=document.id,
        entity_type=document.document_type,
        extracted_data=extracted_data
    )

    return extracted_data



@router.get(
    "/entities/{document_id}"
)
def get_entities(
    document_id: int,
    db: Session = Depends(get_db)
):

    entity = (
        EntityRepository.get_by_document(
            db,
            document_id
        )
    )

    if not entity:

        raise HTTPException(
            status_code=404,
            detail="Entities not found"
        )

    return entity.extracted_data