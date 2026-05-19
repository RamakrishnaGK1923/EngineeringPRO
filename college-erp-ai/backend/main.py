from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api import analytics, chatbot, internships, library, marks, placements, professors, students
from config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Engineering College ERP APIs with analytics and Groq-powered AI assistant.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router)
app.include_router(professors.router)
app.include_router(marks.router)
app.include_router(placements.router)
app.include_router(internships.router)
app.include_router(library.router)
app.include_router(analytics.router)
app.include_router(chatbot.router)


@app.get("/health", tags=["System"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}
