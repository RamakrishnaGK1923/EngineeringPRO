from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services.base_service import fetch_all

SCHEMA = "college_erp"
router = APIRouter(prefix="/internships", tags=["Internships"])


@router.get("")
def list_internships(db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.internships ORDER BY company_name, start_date DESC NULLS LAST")}


@router.get("/company/{company}")
def by_company(company: str, db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.internships WHERE company_name ILIKE :company ORDER BY start_date DESC NULLS LAST", {"company": f"%{company}%"})}
