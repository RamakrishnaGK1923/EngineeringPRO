from typing import Any

from pydantic import BaseModel, Field


class APIResponse(BaseModel):
    data: list[dict[str, Any]] | dict[str, Any]


class ChartResponse(BaseModel):
    labels: list[str]
    values: list[float | int]


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    agent: str
    skills: list[str]
    sql: str | None = None
    data: list[dict[str, Any]] | None = None
