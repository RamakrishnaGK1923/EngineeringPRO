# Engineering College ERP AI Chatbot

Production-ready starter for an Engineering College ERP dashboard with FastAPI, PostgreSQL, Groq LLM orchestration, React, Tailwind CSS, Axios, and Recharts.

## Features

- Modular FastAPI backend with routers, services, Pydantic schemas, CORS, and exception handling
- PostgreSQL access through SQLAlchemy using the `college_erp` schema
- Student, professor, marks, placement, internship, library, and analytics APIs
- AI assistant with agent files, reusable skill markdown, specifications, prompt assembly, and Groq integration
- React dashboard with sidebar navigation, analytics charts, loading states, error states, and chatbot UI

## Backend Setup

```bash
cd college-erp-ai/backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload
```

On Windows, especially inside OneDrive folders, prefer the included PowerShell runner. It avoids Uvicorn reload watching `.venv` package files:

```powershell
cd college-erp-ai/backend
.\run_backend.ps1
```

API documentation:

- Swagger: `http://localhost:8000/docs`
- Health: `http://localhost:8000/health`

## Frontend Setup

```bash
cd college-erp-ai/frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173`.

## Environment

Backend configuration lives in `backend/.env`.

Set `GROQ_API_KEY` before using the AI assistant.

## API Reference

Student APIs:

- `GET /students`
- `GET /students/{student_id}`
- `GET /students/branch/{branch}`
- `GET /students/year/{year}`
- `GET /students/topper`
- `GET /students/backlogs`
- `GET /students/placements`
- `GET /students/internships`

Professor APIs:

- `GET /professors`
- `GET /professors/{professor_id}`
- `GET /professors/branch/{branch}`

Marks APIs:

- `GET /marks/student/{student_id}`
- `GET /marks/semester/{semester}`
- `GET /marks/top-performers`
- `GET /marks/failures`

Placement and internship APIs:

- `GET /placements`
- `GET /placements/highest-package`
- `GET /placements/company/{company}`
- `GET /placements/branch/{branch}`
- `GET /internships`
- `GET /internships/company/{company}`

Library APIs:

- `GET /library/books`
- `GET /library/issues`
- `GET /library/overdue`

Analytics APIs:

- `GET /analytics/branch-wise-students`
- `GET /analytics/placement-stats`
- `GET /analytics/backlog-analysis`
- `GET /analytics/cgpa-distribution`
- `GET /analytics/attendance-analysis`
- `GET /analytics/highest-package`
- `GET /analytics/year-wise-performance`

AI Assistant:

- `POST /chatbot`

Request:

```json
{
  "message": "Show branch wise placement stats"
}
```

Response:

```json
{
  "answer": "...",
  "agent": "analytics_agent.md",
  "skills": ["analytics_queries.md", "placement_queries.md"],
  "sql": "SELECT ...",
  "data": []
}
```

## AI Architecture

Chatbot flow:

`User Question -> Agent Selection -> Skill Selection -> Prompt Assembly -> Groq LLM -> Safe SQL/API Data -> Response`

AI files:

- Agents: `backend/ai/agents/*.md`
- Skills: `backend/ai/skills/*.md`
- Specifications: `backend/ai/specifications/*.md`
- Prompt assembly: `backend/ai/prompts.py`
- Groq client: `backend/ai/llm.py`
- Orchestration service: `backend/services/ai_service.py`

## SQL Safety

The chatbot SQL execution path only allows read-only `SELECT` statements. `DELETE`, `UPDATE`, `DROP`, `TRUNCATE`, `INSERT`, `ALTER`, `CREATE`, `GRANT`, `REVOKE`, and multi-statement SQL are rejected.

All application queries use parameter binding and fully qualified `college_erp` table names.
