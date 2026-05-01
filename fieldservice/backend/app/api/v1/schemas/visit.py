from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import List


class VisitCreate(BaseModel):
    site_id: UUID
    required_skills: List[str] = []
    duration_min: int
    window_start: datetime
    window_end: datetime


class VisitRead(VisitCreate):
    id: UUID
    status: str | None = None
    technician_id: UUID | None = None
    planned_start: datetime | None = None
    planned_end: datetime | None = None

    class Config:
        orm_mode = True
