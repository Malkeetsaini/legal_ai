from pydantic import BaseModel


class CompareRequest(
    BaseModel
):

    doc1: int
    doc2: int