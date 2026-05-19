import re
from pathlib import Path
from typing import Any

from fastapi import HTTPException
from sqlalchemy.orm import Session

from ai.llm import chat_completion
from ai.prompts import build_prompt
from services import analytics_service, placement_service, student_service
from services.base_service import fetch_all

BASE_DIR = Path(__file__).resolve().parents[1]
AI_DIR = BASE_DIR / "ai"
BLOCKED_SQL = re.compile(r"\b(DELETE|UPDATE|DROP|TRUNCATE|INSERT|ALTER|CREATE|GRANT|REVOKE|MERGE|CALL)\b", re.IGNORECASE)
BLOCKED_INTROSPECTION = re.compile(r"\b(pg_catalog|information_schema|pg_|current_setting|version\s*\()\b", re.IGNORECASE)
YEAR_SEMESTERS = {
    "1": [1, 2],
    "first": [1, 2],
    "1st": [1, 2],
    "one": [1, 2],
    "2": [3, 4],
    "second": [3, 4],
    "2nd": [3, 4],
    "two": [3, 4],
    "3": [5, 6],
    "third": [5, 6],
    "3rd": [5, 6],
    "three": [5, 6],
    "4": [7, 8],
    "fourth": [7, 8],
    "4th": [7, 8],
    "four": [7, 8],
}
BRANCH_ALIASES = {
    "cse": "CSE",
    "computer science": "CSE",
    "computer science and engineering": "CSE",
    "ece": "ECE",
    "electronics": "ECE",
    "electronics and communication": "ECE",
    "eee": "EEE",
    "electrical": "EEE",
    "it": "IT",
    "information technology": "IT",
    "mechanical": "Mechanical",
    "mech": "Mechanical",
    "civil": "Civil",
    "biotech": "Biotechnology",
    "biotechnology": "Biotechnology",
    "ai ds": "AI & DS",
    "ai&ds": "AI & DS",
    "ai and ds": "AI & DS",
    "artificial intelligence": "AI & DS",
}


def _read_markdown(relative_path: str) -> str:
    return (AI_DIR / relative_path).read_text(encoding="utf-8")


def select_agent(message: str) -> str:
    text = message.lower()
    if any(word in text for word in ["chart", "analytics", "distribution", "stats", "trend", "analysis"]):
        return "analytics_agent.md"
    if any(word in text for word in ["sql", "query", "database"]):
        return "sql_agent.md"
    return "chatbot_agent.md"


def select_skills(message: str) -> list[str]:
    text = message.lower()
    skills: list[str] = []
    if any(word in text for word in ["student", "cgpa", "attendance", "backlog", "branch", "year"]):
        skills.append("student_queries.md")
    if any(word in text for word in ["analytics", "chart", "stats", "distribution", "performance"]):
        skills.append("analytics_queries.md")
    if any(word in text for word in ["placement", "package", "company", "offer"]):
        skills.append("placement_queries.md")
    if any(word in text for word in ["book", "library", "issue", "overdue"]):
        skills.append("library_queries.md")
    return skills or ["student_queries.md"]


def ensure_safe_select(sql: str) -> None:
    normalized = sql.strip().rstrip(";")
    if not normalized.lower().startswith("select"):
        raise HTTPException(status_code=400, detail="Only SELECT queries are allowed")
    if ";" in normalized or "--" in normalized or "/*" in normalized or BLOCKED_SQL.search(normalized):
        raise HTTPException(status_code=400, detail="Unsafe SQL rejected")
    if BLOCKED_INTROSPECTION.search(normalized):
        raise HTTPException(status_code=400, detail="Database introspection queries are not allowed")
    if "college_erp." not in normalized.lower():
        raise HTTPException(status_code=400, detail="SQL must use schema-qualified college_erp tables")


def _extract_sql(text: str) -> str | None:
    fenced = re.search(r"```sql\s*(.*?)```", text, re.IGNORECASE | re.DOTALL)
    if fenced:
        return fenced.group(1).strip()
    line_match = re.search(r"(SELECT\s+.*)", text, re.IGNORECASE | re.DOTALL)
    return line_match.group(1).strip() if line_match else None


def _detect_branch(text: str) -> str | None:
    normalized = re.sub(r"[^a-z0-9& ]+", " ", text.lower())
    normalized = re.sub(r"\s+", " ", normalized).strip()
    for phrase, branch in sorted(BRANCH_ALIASES.items(), key=lambda item: len(item[0]), reverse=True):
        if re.search(rf"(^|\s){re.escape(phrase)}(\s|$)", normalized):
            return branch
    return None


def _detect_year(text: str) -> tuple[str, list[int]] | None:
    normalized = text.lower()
    match = re.search(r"\b(first|second|third|fourth|1st|2nd|3rd|4th|1|2|3|4|one|two|three|four)\s*(year|yr)?\b", normalized)
    if not match:
        return None
    key = match.group(1)
    semesters = YEAR_SEMESTERS.get(key)
    if not semesters:
        return None
    year_label = {"1": "first", "1st": "first", "one": "first"}.get(key, key)
    year_label = {"2": "second", "2nd": "second", "two": "second"}.get(year_label, year_label)
    year_label = {"3": "third", "3rd": "third", "three": "third"}.get(year_label, year_label)
    year_label = {"4": "fourth", "4th": "four", "four": "fourth"}.get(year_label, year_label)
    return year_label, semesters


def _looks_like_count_question(text: str) -> bool:
    return any(word in text for word in ["count", "how many", "number of", "total", "strength"])


def _student_count_by_branch_year(db: Session, branch: str | None, year: tuple[str, list[int]] | None) -> dict[str, Any]:
    conditions = []
    params: dict[str, Any] = {}

    if branch:
        conditions.append("(b.branch_code ILIKE :branch OR b.branch_name ILIKE :branch)")
        params["branch"] = branch

    if year:
        conditions.append("s.semester = ANY(:semesters)")
        params["semesters"] = year[1]

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    rows = fetch_all(
        db,
        f"""
        SELECT
            COALESCE(b.branch_code, b.branch_name) AS branch,
            COUNT(s.student_id) AS student_count
        FROM college_erp.students s
        JOIN college_erp.branches b ON b.branch_id = s.branch_id
        {where_clause}
        GROUP BY COALESCE(b.branch_code, b.branch_name)
        ORDER BY branch
        """,
        params,
    )

    branch_text = branch or "all branches"
    if year:
        answer = f"Here is the {year[0]} year {branch_text} student count."
    else:
        answer = f"Here is the student count for {branch_text}."

    return {
        "answer": answer,
        "agent": "chatbot_agent.md",
        "skills": ["student_queries.md", "analytics_queries.md"],
        "sql": None,
        "data": rows,
    }


def _students_by_branch_year(db: Session, branch: str | None, year: tuple[str, list[int]] | None) -> dict[str, Any]:
    conditions = []
    params: dict[str, Any] = {}

    if branch:
        conditions.append("(branch_code ILIKE :branch OR branch_name ILIKE :branch)")
        params["branch"] = branch

    if year:
        conditions.append("semester = ANY(:semesters)")
        params["semesters"] = year[1]

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    rows = fetch_all(
        db,
        f"""
        SELECT student_id, full_name, branch_code, branch_name, semester, academic_year, cgpa, attendance_percentage, backlog_count
        FROM college_erp.v_student_profile
        {where_clause}
        ORDER BY student_id
        LIMIT 50
        """,
        params,
    )
    return {
        "answer": f"Here are matching student records, showing {len(rows)} rows.",
        "agent": "chatbot_agent.md",
        "skills": ["student_queries.md"],
        "sql": None,
        "data": rows,
    }


def _internship_branch_extreme(db: Session, least: bool) -> dict[str, Any]:
    direction = "ASC" if least else "DESC"
    rows = fetch_all(
        db,
        f"""
        SELECT
            b.branch_name,
            COUNT(i.internship_id) AS internship_count
        FROM college_erp.branches b
        LEFT JOIN college_erp.students s ON s.branch_id = b.branch_id
        LEFT JOIN college_erp.internships i ON i.student_id = s.student_id
        GROUP BY b.branch_name
        ORDER BY internship_count {direction}, b.branch_name
        LIMIT 1
        """,
    )
    label = "least" if least else "highest"
    return {
        "answer": f"Here is the branch with the {label} internship count.",
        "agent": "analytics_agent.md",
        "skills": ["analytics_queries.md", "student_queries.md"],
        "sql": None,
        "data": rows,
    }


def _internship_branch_counts(db: Session) -> dict[str, Any]:
    rows = fetch_all(
        db,
        """
        SELECT
            b.branch_name,
            COUNT(i.internship_id) AS internship_count
        FROM college_erp.branches b
        LEFT JOIN college_erp.students s ON s.branch_id = b.branch_id
        LEFT JOIN college_erp.internships i ON i.student_id = s.student_id
        GROUP BY b.branch_name
        ORDER BY b.branch_name
        """,
    )
    return {
        "answer": "Here are branch-wise internship counts.",
        "agent": "analytics_agent.md",
        "skills": ["analytics_queries.md", "student_queries.md"],
        "sql": None,
        "data": rows,
    }


def answer_common_question(db: Session, message: str) -> dict[str, Any] | None:
    text = message.lower()
    branch = _detect_branch(text)
    year = _detect_year(text)

    if "internship" in text and any(word in text for word in ["least", "lowest", "minimum", "min"]):
        return _internship_branch_extreme(db, least=True)

    if "internship" in text and any(word in text for word in ["highest", "most", "maximum", "max", "top"]):
        return _internship_branch_extreme(db, least=False)

    if "internship" in text and ("branch" in text or "wise" in text or "count" in text):
        return _internship_branch_counts(db)

    if ("student" in text or branch or year) and _looks_like_count_question(text):
        return _student_count_by_branch_year(db, branch, year)

    if ("student" in text or branch or year) and branch and year:
        return _students_by_branch_year(db, branch, year)

    if "branch" in text and ("student count" in text or "students count" in text or "wise students" in text):
        data = analytics_service.branch_wise_students(db)
        rows = [{"branch": label, "student_count": value} for label, value in zip(data["labels"], data["values"])]
        return {
            "answer": "Here is the branch-wise student count.",
            "agent": "analytics_agent.md",
            "skills": ["analytics_queries.md", "student_queries.md"],
            "sql": None,
            "data": rows,
        }

    if "placement" in text and ("branch" in text or "stats" in text or "count" in text):
        data = analytics_service.placement_stats(db)
        rows = [{"branch": label, "placement_count": value} for label, value in zip(data["labels"], data["values"])]
        return {
            "answer": "Here are the branch-wise placement counts.",
            "agent": "analytics_agent.md",
            "skills": ["analytics_queries.md", "placement_queries.md"],
            "sql": None,
            "data": rows,
        }

    if "highest package" in text or "highest placement" in text:
        return {
            "answer": "Here is the highest package record.",
            "agent": "chatbot_agent.md",
            "skills": ["placement_queries.md"],
            "sql": None,
            "data": [placement_service.get_highest_package(db)],
        }

    if "topper" in text or "top student" in text:
        return {
            "answer": "Here is the current topper by CGPA.",
            "agent": "chatbot_agent.md",
            "skills": ["student_queries.md"],
            "sql": None,
            "data": [student_service.get_topper(db)],
        }

    if "backlog" in text:
        rows = student_service.get_students_with_backlogs(db)[:50]
        return {
            "answer": f"Here are {len(rows)} students with backlogs, showing the first 50 records when available.",
            "agent": "chatbot_agent.md",
            "skills": ["student_queries.md"],
            "sql": None,
            "data": rows,
        }

    if "overdue" in text or "library" in text:
        rows = fetch_all(db, "SELECT * FROM college_erp.v_overdue_books ORDER BY due_date LIMIT 50")
        return {
            "answer": f"Here are overdue library records, showing {len(rows)} records.",
            "agent": "chatbot_agent.md",
            "skills": ["library_queries.md"],
            "sql": None,
            "data": rows,
        }

    if "attendance" in text:
        if "year" in text and any(word in text for word in ["department", "branch", "each", "wise"]):
            result = analytics_service.attendance_by_department_year(db)
            return {
                "answer": "Here is average attendance percentage by department for each admission year.",
                "agent": "analytics_agent.md",
                "skills": ["analytics_queries.md", "student_queries.md"],
                "sql": None,
                "data": result["table"],
            }
        data = analytics_service.attendance_analysis(db)
        rows = [{"branch": label, "average_attendance": value} for label, value in zip(data["labels"], data["values"])]
        return {
            "answer": "Here is branch-wise average attendance.",
            "agent": "analytics_agent.md",
            "skills": ["analytics_queries.md", "student_queries.md"],
            "sql": None,
            "data": rows,
        }

    if "cgpa distribution" in text:
        data = analytics_service.cgpa_distribution(db)
        rows = [{"cgpa_range": label, "student_count": value} for label, value in zip(data["labels"], data["values"])]
        return {
            "answer": "Here is the CGPA distribution.",
            "agent": "analytics_agent.md",
            "skills": ["analytics_queries.md"],
            "sql": None,
            "data": rows,
        }

    return None


def answer_question(db: Session, message: str) -> dict[str, Any]:
    common_answer = answer_common_question(db, message)
    if common_answer:
        return common_answer

    agent_name = select_agent(message)
    skill_names = select_skills(message)
    agent = _read_markdown(f"agents/{agent_name}")
    skills = "\n\n".join(_read_markdown(f"skills/{skill}") for skill in skill_names)
    specs = "\n\n".join(
        _read_markdown(f"specifications/{name}")
        for name in ["db_schema.md", "api_rules.md", "response_format.md"]
    )
    prompt = build_prompt(agent=agent, skills=skills, specifications=specs, user_question=message)
    llm_answer = chat_completion(prompt)
    sql = _extract_sql(llm_answer)
    data = None

    if sql:
        ensure_safe_select(sql)
        data = fetch_all(db, sql)

    return {
        "answer": llm_answer,
        "agent": agent_name,
        "skills": skill_names,
        "sql": sql,
        "data": data,
    }
