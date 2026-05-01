import uuid
from sqlalchemy import Column, String, Integer, JSON, Float

from .base import Base


class Technician(Base):
    __tablename__ = "technicians"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    email = Column(String)
    hourly_cost_cents = Column(Integer, default=0)
    skills = Column(JSON, default=list)
    certifications = Column(JSON, default=list)
    home_lat = Column(Float, default=0.0)
    home_lon = Column(Float, default=0.0)
