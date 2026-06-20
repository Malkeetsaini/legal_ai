from sqlalchemy.orm import Session

from app.models.document import Document

from app.repositories.document_repository import (
    DocumentRepository
)


class UploadService:

    @staticmethod
    def create_document(
        db: Session,
        user_id: int,
        filename: str,
        original_filename: str,
        filepath: str,
        file_size: int,
        content_type: str
    ):

        document = Document(
            user_id=user_id,
            filename=filename,
            original_filename=original_filename,
            file_path=filepath,
            file_size=file_size,
            content_type=content_type
        )

        return DocumentRepository.create(
            db,
            document
        )