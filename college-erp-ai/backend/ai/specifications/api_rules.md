# API Rules

- All backend APIs return JSON.
- Analytics APIs return `{ "labels": [], "values": [] }`.
- Use FastAPI routers and service modules.
- Handle missing records with 404.
- Handle database failures with 500.
- Do not hardcode frontend-specific formatting into core services except chart-ready analytics responses.
