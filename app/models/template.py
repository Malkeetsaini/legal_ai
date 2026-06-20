from sqlalchemy import Column
from sqlalchemy import BigInteger
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class Template(Base):

    __tablename__ = "templates"

    id = Column(
        BigInteger,
        primary_key=True
    )

    name = Column(
        String(255)
    )

    document_type = Column(
        String(100)
    )

    template_file = Column(
        String(500)
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )