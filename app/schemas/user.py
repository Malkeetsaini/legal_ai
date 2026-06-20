from pydantic import BaseModel
from pydantic import EmailStr


class UserResponse(BaseModel):

    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True