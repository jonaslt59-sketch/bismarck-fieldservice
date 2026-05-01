import uuid
from sqlalchemy import Column, String, ForeignKey

from .base import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    site_id = Column(String, ForeignKey("sites.id"))
    type = Column(String)
    priority = Column(String)
    sla_window = Column(String)
    status = Column(String)
