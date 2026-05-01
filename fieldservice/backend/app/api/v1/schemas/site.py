from pydantic import BaseModel
from uuid import UUID


class SiteCreate(BaseModel):
    customer_id: UUID
    address: str
    lat: float
    lon: float


class SiteRead(SiteCreate):
    id: UUID

    class Config:
        orm_mode = True
