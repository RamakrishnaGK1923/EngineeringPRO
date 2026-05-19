from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services import placement_service

router = APIRouter(prefix="/placements", tags=["Placements"])


@router.get("")
def list_placements(db: Session = Depends(get_db)):
    return {"data": placement_service.get_placements(db)}


@router.get("/highest-package")
def highest_package(db: Session = Depends(get_db)):
    return {"data": placement_service.get_highest_package(db)}


@router.get("/company/{company}")
def by_company(company: str, db: Session = Depends(get_db)):
    return {"data": placement_service.get_placements_by_company(db, company)}


@router.get("/branch/{branch}")
def by_branch(branch: str, db: Session = Depends(get_db)):
    return {"data": placement_service.get_placements_by_branch(db, branch)}
