from pydantic import BaseModel


class GenerateTemplateRequest(
    BaseModel
):

    document_id: int

    template_id: int