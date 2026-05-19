from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services.base_service import fetch_all

SCHEMA = "college_erp"
router = APIRouter(prefix="/marks", tags=["Marks"])


@router.get("/student/{student_id}")
def student_marks(student_id: int, db: Session = Depends(get_db)):
    return {
        "data": fetch_all(
            db,
            f"""
            SELECT m.*, sub.subject_code, sub.subject_name
            FROM {SCHEMA}.semester_marks m
            LEFT JOIN {SCHEMA}.subjects sub ON sub.subject_id = m.subject_id
            WHERE m.student_id = :student_id
            ORDER BY m.semester_id, sub.subject_name
            """,
            {"student_id": student_id},
        )
    }


@router.get("/semester/{semester}")
def semester_marks(semester: int, db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.semester_marks WHERE semester_id = :semester ORDER BY total_marks DESC NULLS LAST", {"semester": semester})}


@router.get("/top-performers")
def top_performers(db: Session = Depends(get_db)):
    return {
        "data": fetch_all(
            db,
            f"""
            SELECT s.student_id, s.first_name, s.last_name, b.branch_code, ROUND(AVG(m.total_marks), 2) AS average_marks
            FROM {SCHEMA}.students s
            JOIN {SCHEMA}.semester_marks m ON m.student_id = s.student_id
            LEFT JOIN {SCHEMA}.branches b ON b.branch_id = s.branch_id
            GROUP BY s.student_id, s.first_name, s.last_name, b.branch_code
            ORDER BY average_marks DESC NULLS LAST
            LIMIT 10
            """,
        )
    }


@router.get("/failures")
def failures(db: Session = Depends(get_db)):
    return {"data": fetch_all(db, f"SELECT * FROM {SCHEMA}.semester_marks WHERE result ILIKE 'fail' OR total_marks < 40 ORDER BY semester_id, total_marks")}
