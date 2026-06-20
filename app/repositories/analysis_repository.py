from app.models.contract_analysis import (
    ContractAnalysis
)


class AnalysisRepository:

    @staticmethod
    def create(
        db,
        document_id,
        analysis
    ):

        record = ContractAnalysis(
            document_id=document_id,
            score=analysis["score"],
            risk_level=analysis["risk"],
            analysis_json=analysis
        )

        db.add(record)

        db.commit()

        db.refresh(record)

        return record

    @staticmethod
    def get_by_document(
        db,
        document_id
    ):

        return (
            db.query(ContractAnalysis)
            .filter(
                ContractAnalysis.document_id
                == document_id
            )
            .first()
        )