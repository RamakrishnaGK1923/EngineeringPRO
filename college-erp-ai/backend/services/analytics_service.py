from sqlalchemy.orm import Session

from services.base_service import fetch_all

SCHEMA = "college_erp"


def chart(rows, label_key: str, value_key: str):
    values = []
    for row in rows:
        value = row[value_key] or 0
        values.append(float(value) if hasattr(value, "as_tuple") else value)
    return {"labels": [str(row[label_key]) for row in rows], "values": values}


def branch_wise_students(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT b.branch_code, COUNT(s.student_id) AS total
        FROM {SCHEMA}.branches b
        LEFT JOIN {SCHEMA}.students s ON s.branch_id = b.branch_id
        GROUP BY b.branch_code
        ORDER BY b.branch_code
        """,
    )
    return chart(rows, "branch_code", "total")


def placement_stats(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT branch_code, total_offers AS total
        FROM {SCHEMA}.v_placement_summary
        ORDER BY branch_code
        """,
    )
    return chart(rows, "branch_code", "total")


def backlog_analysis(db: Session):
    rows = fetch_all(db, f"SELECT branch_code, total_backlogs AS total FROM {SCHEMA}.v_backlog_summary ORDER BY branch_code")
    return chart(rows, "branch_code", "total")


def cgpa_distribution(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT bucket, COUNT(*) AS total
        FROM (
            SELECT CASE
                WHEN cgpa >= 9 THEN '9-10'
                WHEN cgpa >= 8 THEN '8-8.99'
                WHEN cgpa >= 7 THEN '7-7.99'
                WHEN cgpa >= 6 THEN '6-6.99'
                ELSE '<6'
            END AS bucket
            FROM {SCHEMA}.students
        ) x
        GROUP BY bucket
        ORDER BY bucket
        """,
    )
    return chart(rows, "bucket", "total")


def attendance_analysis(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT b.branch_code, ROUND(AVG(s.attendance_percentage), 2) AS avg_attendance
        FROM {SCHEMA}.students s
        JOIN {SCHEMA}.branches b ON b.branch_id = s.branch_id
        GROUP BY b.branch_code
        ORDER BY b.branch_code
        """,
    )
    return chart(rows, "branch_code", "avg_attendance")


def attendance_by_department_year(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT
            b.branch_code,
            b.branch_name,
            s.admission_year,
            ROUND(AVG(s.attendance_percentage), 2) AS avg_attendance
        FROM {SCHEMA}.students s
        JOIN {SCHEMA}.branches b ON b.branch_id = s.branch_id
        GROUP BY b.branch_code, b.branch_name, s.admission_year
        ORDER BY s.admission_year, b.branch_code
        """,
    )
    years = sorted({row["admission_year"] for row in rows})
    branches = sorted({row["branch_code"] for row in rows})
    matrix = []

    for year in years:
        item = {"year": year}
        for branch in branches:
            match = next((row for row in rows if row["admission_year"] == year and row["branch_code"] == branch), None)
            value = match["avg_attendance"] if match else 0
            item[branch] = float(value) if hasattr(value, "as_tuple") else value
        matrix.append(item)

    table = [
        {
            "admission_year": row["admission_year"],
            "branch_code": row["branch_code"],
            "branch_name": row["branch_name"],
            "avg_attendance": float(row["avg_attendance"]) if hasattr(row["avg_attendance"], "as_tuple") else row["avg_attendance"],
        }
        for row in rows
    ]

    return {"years": years, "branches": branches, "matrix": matrix, "table": table}


def highest_package(db: Session):
    rows = fetch_all(
        db,
        f"""
        SELECT branch_code, highest_package
        FROM {SCHEMA}.v_placement_summary
        ORDER BY branch_code
        """,
    )
    return chart(rows, "branch_code", "highest_package")


def year_wise_performance(db: Session):
    rows = fetch_all(db, f"SELECT academic_year, ROUND(AVG(cgpa), 2) AS avg_cgpa FROM {SCHEMA}.students GROUP BY academic_year ORDER BY academic_year")
    return chart(rows, "academic_year", "avg_cgpa")
