from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import get_db
from services import analytics_service

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/branch-wise-students")
def branch_wise_students(db: Session = Depends(get_db)):
    return analytics_service.branch_wise_students(db)


@router.get("/placement-stats")
def placement_stats(db: Session = Depends(get_db)):
    return analytics_service.placement_stats(db)


@router.get("/backlog-analysis")
def backlog_analysis(db: Session = Depends(get_db)):
    return analytics_service.backlog_analysis(db)


@router.get("/cgpa-distribution")
def cgpa_distribution(db: Session = Depends(get_db)):
    return analytics_service.cgpa_distribution(db)


@router.get("/attendance-analysis")
def attendance_analysis(db: Session = Depends(get_db)):
    return analytics_service.attendance_analysis(db)


@router.get("/attendance-by-department-year")
def attendance_by_department_year(db: Session = Depends(get_db)):
    return analytics_service.attendance_by_department_year(db)


@router.get("/highest-package")
def highest_package(db: Session = Depends(get_db)):
    return analytics_service.highest_package(db)


@router.get("/year-wise-performance")
def year_wise_performance(db: Session = Depends(get_db)):
    return analytics_service.year_wise_performance(db)
