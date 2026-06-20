import pysqlite3
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

from fastapi import FastAPI

from app.api.v1.auth import router as auth_router
from app.api.v1.documents import (
    router as document_router
)

from app.api.v1.templates import (
    router as template_router
)

from app.api.v1.summary import (
    router as summary_router
)

from app.core.database import engine
from app.core.database import Base

from app.models.user import User
from app.models.document import Document

from app.api.v1.clauses import (
    router as clause_router
)

from app.api.v1.analyzer import (
    router as analyzer_router
)

from app.api.v1.comparison import router as comparison_router

from app.api.v1.chat import (
    router as chat_router
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Legal AI API"
)

app.include_router(auth_router)
app.include_router(document_router)

app.include_router(
    summary_router
)

app.include_router(
    template_router
)

app.include_router(
    clause_router
)

app.include_router(
    analyzer_router
)

app.include_router(comparison_router)

app.include_router(
    chat_router
)