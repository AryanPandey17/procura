# Backend

FastAPI backend for the procurement intelligence demo. The default path is deterministic mock mode, so the vertical slice can run without paid API keys.

## Setup

```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload
```

## Quality Checks

```bash
uv run ruff check .
uv run mypy app
uv run pytest
```

## Safety Boundary

Supplier messages can be drafted freely, but sending requires a persisted approval with:

- `status="approved"`
- matching `action_type="send_supplier_message"`
- matching payload hash for the message

The service rejects sends that do not meet all three conditions.

