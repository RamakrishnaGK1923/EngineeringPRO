from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services.base_service import fetch_all

SCHEMA = "college_erp"
router = APIRouter(prefix="/library", tags=["Library"])


@router.get("/books")
def books(db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.library_books ORDER BY title")}


@router.get("/issues")
def issues(db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.library_issues ORDER BY issued_at DESC NULLS LAST")}


@router.get("/overdue")
def overdue(db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.v_overdue_books ORDER BY due_date")}
