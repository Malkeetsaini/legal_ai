from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy import Text
from sqlalchemy.sql import func

from app.core.database import Base


class DocumentClause(Base):

    __tablename__ = "document_clauses"

    id = Column(
        BigInteger,
        primary_key=True
    )

    document_id = Column(
        BigInteger,
        ForeignKey("documents.id")
    )

    clause_type = Column(
        String(100)
    )

    clause_text = Column(
        Text
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )