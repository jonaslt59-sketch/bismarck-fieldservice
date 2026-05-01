from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import deps
from app.models.visit import Visit
from app.api.v1.schemas import visit as schemas

router = APIRouter()


@router.post("/", response_model=schemas.VisitRead)
def create_visit(payload: schemas.VisitCreate, db: Session = Depends(deps.get_db)):
    obj = Visit(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/", response_model=list[schemas.VisitRead])
def list_visits(db: Session = Depends(deps.get_db)):
    return db.query(Visit).all()
