from pydantic import BaseModel, EmailStr
from uuid import UUID


class CustomerCreate(BaseModel):
    name: str
    email: EmailStr | None = None
    phone: str | None = None


class CustomerRead(CustomerCreate):
    id: UUID

    class Config:
        orm_mode = True
