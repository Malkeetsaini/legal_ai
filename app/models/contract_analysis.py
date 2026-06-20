from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import JSON
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class ContractAnalysis(Base):

    __tablename__ = "contract_analysis"

    id = Column(
        BigInteger,
        primary_key=True
    )

    document_id = Column(
        BigInteger,
        ForeignKey("documents.id")
    )

    score = Column(Integer)

    risk_level = Column(
        String(50)
    )

    analysis_json = Column(JSON)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )