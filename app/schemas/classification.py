from pydantic import BaseModel


class ClassificationResponse(
    BaseModel
):
    type: str