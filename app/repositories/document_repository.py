from sqlalchemy.orm import Session

from app.models.document import Document


class DocumentRepository:

    @staticmethod
    def create(
        db: Session,
        document: Document
    ):
        db.add(document)
        db.commit()
        db.refresh(document)
        return document

    @staticmethod
    def get_all(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Document)
            .filter(
                Document.user_id == user_id
            )
            .all()
        )

    @staticmethod
    def get_by_id(
        db: Session,
        document_id: int
    ):
        return (
            db.query(Document)
            .filter(
                Document.id == document_id
            )
            .first()
        )
    @staticmethod
    def update_text(
        db,
        document,
        text,
        pages
    ):
        print("-----------------")
        print(document)
        print(document.id)
        print(document.text_content)
        print(text)
        document.text_content = text
        document.total_pages = pages
        document.extraction_status = "completed"

        db.commit()
        db.refresh(document)

        return document



    @staticmethod
    def update_document_type(
        db,
        document,
        document_type
    ):
        document.document_type = (
            document_type
        )
    
        db.commit()
    
        db.refresh(document)
    
        return document


    @staticmethod
    def update_summary(
        db,
        document,
        summary
    ):
        document.summary = summary

        db.commit()

        db.refresh(document)

        return document