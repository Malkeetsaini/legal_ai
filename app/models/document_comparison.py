from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy import JSON
from sqlalchemy.sql import func

from app.core.database import Base


class DocumentComparison(Base):

    __tablename__ = "document_comparisons"

    id = Column(
        BigInteger,
        primary_key=True,
        index=True
    )

    document_1_id = Column(
        BigInteger,
        ForeignKey("documents.id")
    )

    document_2_id = Column(
        BigInteger,
        ForeignKey("documents.id")
    )

    comparison_result = Column(
        JSON
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )