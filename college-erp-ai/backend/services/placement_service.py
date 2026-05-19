from sqlalchemy.orm import Session

from services.base_service import fetch_all, fetch_one

SCHEMA = "college_erp"


def get_placements(db: Session):
    return fetch_all(db, f"SELECT * FROM {SCHEMA}.placements ORDER BY package_lpa DESC NULLS LAST")


def get_highest_package(db: Session):
    return fetch_one(db, f"SELECT * FROM {SCHEMA}.placements ORDER BY package_lpa DESC NULLS LAST LIMIT 1")


def get_placements_by_company(db: Session, company: str):
    return fetch_all(db, f"SELECT * FROM {SCHEMA}.placements WHERE company_name ILIKE :company", {"company": f"%{company}%"})


def get_placements_by_branch(db: Session, branch: str):
    return fetch_all(
        db,
        f"""
        SELECT p.*
        FROM {SCHEMA}.placements p
        JOIN {SCHEMA}.students s ON s.student_id = p.student_id
        JOIN {SCHEMA}.branches b ON b.branch_id = s.branch_id
        WHERE b.branch_code ILIKE :branch OR b.branch_name ILIKE :branch
        ORDER BY p.package_lpa DESC NULLS LAST
        """,
        {"branch": f"%{branch}%"},
    )
