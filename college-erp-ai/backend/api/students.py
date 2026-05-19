from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services import student_service

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("")
def list_students(db: Session = Depends(get_db)):
    return {"data": student_service.get_students(db)}


@router.get("/topper")
def topper(db: Session = Depends(get_db)):
    return {"data": student_service.get_topper(db)}


@router.get("/backlogs")
def backlogs(db: Session = Depends(get_db)):
    return {"data": student_service.get_students_with_backlogs(db)}


@router.get("/placements")
def placements(db: Session = Depends(get_db)):
    return {"data": student_service.get_placed_students(db)}


@router.get("/internships")
def internships(db: Session = Depends(get_db)):
    return {"data": student_service.get_internship_students(db)}


@router.get("/{student_id}")
def student(student_id: int, db: Session = Depends(get_db)):
    return {"data": student_service.get_student(db, student_id)}


@router.get("/branch/{branch}")
def by_branch(branch: str, db: Session = Depends(get_db)):
    return {"data": student_service.get_students_by_branch(db, branch)}


@router.get("/year/{year}")
def by_year(year: int, db: Session = Depends(get_db)):
    return {"data": student_service.get_students_by_year(db, year)}
