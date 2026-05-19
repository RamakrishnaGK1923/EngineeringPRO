from typing import Any

from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


def fetch_all(db: Session, query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    try:
        result = db.execute(text(query), params or {})
        return [dict(row._mapping) for row in result]
    except SQLAlchemyError as exc:
        raise HTTPException(status_code=500, detail="Database query failed") from exc


def fetch_one(db: Session, query: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    rows = fetch_all(db, query, params)
    if not rows:
        raise HTTPException(status_code=404, detail="Record not found")
    return rows[0]
