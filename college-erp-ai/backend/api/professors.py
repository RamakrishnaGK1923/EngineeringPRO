from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services.base_service import fetch_all, fetch_one

SCHEMA = "college_erp"
router = APIRouter(prefix="/professors", tags=["Professors"])


@router.get("")
def list_professors(db: Session = Depends(get_db)):
    return {
        "data": fetch_all(
            db,
            f"""
            SELECT p.*, b.branch_code, b.branch_name
            FROM {SCHEMA}.professors p
            LEFT JOIN {SCHEMA}.branches b ON b.branch_id = p.branch_id
            ORDER BY p.professor_id
            """,
        )
    }


@router.get("/{professor_id}")
def professor(professor_id: int, db: Session = Depends(get_db)):
    return {"data": fetch_one(db, f"SELECT * FROM {SCHEMA}.professors WHERE professor_id = :professor_id", {"professor_id": professor_id})}


@router.get("/branch/{branch}")
def by_branch(branch: str, db: Session = Depends(get_db)):
    return {
        "data": fetch_all(
            db,
            f"""
            SELECT p.*, b.branch_code, b.branch_name
            FROM {SCHEMA}.professors p
            JOIN {SCHEMA}.branches b ON b.branch_id = p.branch_id
            WHERE b.branch_code ILIKE :branch OR b.branch_name ILIKE :branch
            ORDER BY p.professor_id
            """,
            {"branch": f"%{branch}%"},
        )
    }
