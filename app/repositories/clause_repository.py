from app.models.document_clause import (
    DocumentClause
)


class ClauseRepository:

    @staticmethod
    def create(
        db,
        document_id,
        clause_type,
        clause_text
    ):

        clause = DocumentClause(
            document_id=document_id,
            clause_type=clause_type,
            clause_text=clause_text
        )

        db.add(clause)

        db.commit()

        db.refresh(clause)

        return clause

    @staticmethod
    def get_by_document(
        db,
        document_id
    ):

        return (
            db.query(DocumentClause)
            .filter(
                DocumentClause.document_id
                == document_id
            )
            .all()
        )