from sqlalchemy import Column
from sqlalchemy import String
from sqlalchemy import BigInteger
from sqlalchemy import Integer
from sqlalchemy.dialects.mysql import LONGTEXT
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class Document(Base):

    __tablename__ = "documents"

    id = Column(
        BigInteger,
        primary_key=True,
        index=True
    )

    user_id = Column(
        BigInteger,
        ForeignKey("users.id")
    )

    filename = Column(String(500))

    original_filename = Column(
        String(500)
    )

    file_path = Column(String(1000))

    file_size = Column(BigInteger)
    text_content = Column(LONGTEXT)
    total_pages = Column(Integer)
    extraction_status = Column(
        String(500)
    )

    content_type = Column(
        String(100)
    )

    document_type = Column(
        String(100)
    )

    status = Column(
        String(50),
        default="uploaded"
    )

    created_at = Column(
        DateTime,
        server_default=func.now()
    )