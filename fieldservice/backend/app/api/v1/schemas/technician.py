from pydantic import BaseModel, EmailStr
from uuid import UUID
from typing import List


class TechnicianCreate(BaseModel):
    name: str
    email: EmailStr | None = None
    hourly_cost_cents: int = 0
    skills: List[str] = []
    certifications: List[str] = []
    home_lat: float = 0.0
    home_lon: float = 0.0


class TechnicianRead(TechnicianCreate):
    id: UUID

    class Config:
        orm_mode = True
