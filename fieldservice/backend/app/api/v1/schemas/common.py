from datetime import datetime
from pydantic import BaseModel
from uuid import UUID


class IDModel(BaseModel):
    id: UUID


class TimeWindow(BaseModel):
    start: datetime
    end: datetime
