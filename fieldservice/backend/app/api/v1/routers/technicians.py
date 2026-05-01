from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import deps
from app.models.technician import Technician
from app.api.v1.schemas import technician as schemas

router = APIRouter()


@router.post("/", response_model=schemas.TechnicianRead)
def create_technician(payload: schemas.TechnicianCreate, db: Session = Depends(deps.get_db)):
    obj = Technician(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/", response_model=list[schemas.TechnicianRead])
def list_technicians(db: Session = Depends(deps.get_db)):
    return db.query(Technician).all()
