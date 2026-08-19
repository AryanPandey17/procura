# AI Business Intelligence and Agent Workspace

Production-shaped demo platform for AI-assisted business workflows. The app includes a runnable React frontend and a mock-safe FastAPI/LangGraph backend with typed schemas, general business reports, RAG retrieval, supplier scoring, RFQ generation, approval gates, approval resume, run tracing, uploads, and tests.

## Current Status

- Frontend: Premium React + Vite + Tailwind UI with landing, auth, pricing, dashboard and playground pages wired to backend APIs.
- Backend: FastAPI mock-mode implementation with deterministic general business and procurement workflows.
- Supabase: Initial SQL migration and seed file prepared for PostgreSQL, pgvector, and RLS.

Try this in the playground:

```text
How do I start a profitable AI business for small businesses?
```

The procurement module still works:

```text
Find suppliers for 5000 custom insulated stainless steel bottles for gyms in the US, target price under $8, MOQ 5000, delivery in 45 days.
```

## Backend Setup

```bash
cd backend
UV_CACHE_DIR=.uv-cache uv sync
UV_CACHE_DIR=.uv-cache uv run uvicorn app.main:app --reload
```

## Backend Checks

```bash
cd backend
UV_CACHE_DIR=.uv-cache uv run ruff check .
UV_CACHE_DIR=.uv-cache uv run mypy app
UV_CACHE_DIR=.uv-cache uv run pytest
```

## Frontend Scaffold Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the backend at `VITE_API_BASE_URL`, defaulting to `http://localhost:8000`.
