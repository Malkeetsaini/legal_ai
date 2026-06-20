from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import JSON
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class ExtractedEntity(Base):

    __tablename__ = "extracted_entities"

    id = Column(
        BigInteger,
        primary_key=True,
        index=True
    )

    document_id = Column(
        BigInteger,
        ForeignKey("documents.id")
    )

    entity_type = Column(
        String(100)
    )

    extracted_data = Column(JSON)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )