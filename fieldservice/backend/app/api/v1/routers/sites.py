from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import deps
from app.models.site import Site
from app.api.v1.schemas import site as schemas

router = APIRouter()


@router.post("/", response_model=schemas.SiteRead)
def create_site(payload: schemas.SiteCreate, db: Session = Depends(deps.get_db)):
    obj = Site(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/", response_model=list[schemas.SiteRead])
def list_sites(db: Session = Depends(deps.get_db)):
    return db.query(Site).all()
