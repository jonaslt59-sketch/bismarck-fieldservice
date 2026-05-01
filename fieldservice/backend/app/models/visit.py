import uuid
from sqlalchemy import Column, String, Integer, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship

from .base import Base


class Visit(Base):
    __tablename__ = "visits"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String, ForeignKey("projects.id"), nullable=True)
    site_id = Column(String, ForeignKey("sites.id"))
    required_skills = Column(JSON, default=list)
    duration_min = Column(Integer, default=60)
    window_start = Column(DateTime)
    window_end = Column(DateTime)
    status = Column(String, default="open")
    planned_start = Column(DateTime, nullable=True)
    planned_end = Column(DateTime, nullable=True)
    technician_id = Column(String, ForeignKey("technicians.id"), nullable=True)
    route_seq = Column(Integer, nullable=True)

    site = relationship("Site")
