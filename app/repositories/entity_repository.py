from sqlalchemy.orm import Session

from app.models.extracted_entity import (
    ExtractedEntity
)


class EntityRepository:

    @staticmethod
    def create(
        db: Session,
        document_id: int,
        entity_type: str,
        extracted_data: dict
    ):

        entity = ExtractedEntity(
            document_id=document_id,
            entity_type=entity_type,
            extracted_data=extracted_data
        )

        db.add(entity)

        db.commit()

        db.refresh(entity)

        return entity

    @staticmethod
    def get_by_document(
        db: Session,
        document_id: int
    ):

        return (
            db.query(ExtractedEntity)
            .filter(
                ExtractedEntity.document_id
                == document_id
            )
            .first()
        )