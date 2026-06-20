from app.models.document_comparison import (
    DocumentComparison
)


class ComparisonRepository:

    @staticmethod
    def create(
        db,
        doc1_id,
        doc2_id,
        result
    ):

        record = DocumentComparison(
            document_1_id=doc1_id,
            document_2_id=doc2_id,
            comparison_result=result
        )

        db.add(record)

        db.commit()

        db.refresh(record)

        return record