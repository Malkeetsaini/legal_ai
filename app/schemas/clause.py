from pydantic import BaseModel


class ClauseResponse(
    BaseModel
):
    clauses: dict