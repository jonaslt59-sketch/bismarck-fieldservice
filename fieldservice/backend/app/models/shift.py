import uuid
from sqlalchemy import Column, Date, Time, ForeignKey, JSON, String

from .base import Base


class Shift(Base):
    __tablename__ = "shifts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    technician_id = Column(String, ForeignKey("technicians.id"))
    day = Column(Date)
    start_time = Column(Time)
    end_time = Column(Time)
    breaks = Column(JSON, default=list)
