from sqlalchemy.orm import Session

from services.base_service import fetch_all, fetch_one

SCHEMA = "college_erp"


def get_students(db: Session):
    return fetch_all(db, f"SELECT * FROM {SCHEMA}.v_student_profile ORDER BY student_id")


def get_student(db: Session, student_id: int):
    return fetch_one(db, f"SELECT * FROM {SCHEMA}.v_student_profile WHERE student_id = :student_id", {"student_id": student_id})


def get_students_by_branch(db: Session, branch: str):
    return fetch_all(
        db,
        f"""
        SELECT *
        FROM {SCHEMA}.v_student_profile
        WHERE branch_code ILIKE :branch OR branch_name ILIKE :branch
        ORDER BY student_id
        """,
        {"branch": f"%{branch}%"},
    )


def get_students_by_year(db: Session, year: int):
    return fetch_all(db, f"SELECT * FROM {SCHEMA}.v_student_profile WHERE admission_year = :year ORDER BY student_id", {"year": year})


def get_topper(db: Session):
    return fetch_one(db, f"SELECT * FROM {SCHEMA}.v_student_profile ORDER BY cgpa DESC NULLS LAST LIMIT 1")


def get_students_with_backlogs(db: Session):
    return fetch_all(db, f"SELECT * FROM {SCHEMA}.v_student_profile WHERE COALESCE(backlog_count, 0) > 0 ORDER BY backlog_count DESC")


def get_placed_students(db: Session):
    return fetch_all(
        db,
        f"""
        SELECT s.*, p.company_name, p.package_lpa, p.role, p.placement_status
        FROM {SCHEMA}.v_student_profile s
        JOIN {SCHEMA}.placements p ON p.student_id = s.student_id
        ORDER BY p.package_lpa DESC NULLS LAST
        """,
    )


def get_internship_students(db: Session):
    return fetch_all(
        db,
        f"""
        SELECT s.*, i.company_name, i.stipend_monthly, i.role, i.status
        FROM {SCHEMA}.v_student_profile s
        JOIN {SCHEMA}.internships i ON i.student_id = s.student_id
        ORDER BY i.company_name
        """,
    )
