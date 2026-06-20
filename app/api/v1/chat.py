from fastapi import APIRouter

from app.schemas.chat import (
    ChatRequest
)

from app.rag.qa_service import (
    QAService
)

router = APIRouter(
    prefix="/chat",
    tags=["RAG Chat"]
)


@router.post("")
def ask_question(
    request: ChatRequest
):

    return QAService.ask(
        request.question
    )