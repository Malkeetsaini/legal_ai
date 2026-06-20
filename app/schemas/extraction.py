from pydantic import BaseModel


class ExtractionResponse(
    BaseModel
):
    data: dict