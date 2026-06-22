# bahn-abgefahren-backend

Backend for the "Bahn-Abgefahren" betting app, built using FastAPI.

## Getting Started

1. Install dependencies:

```powershell
uv sync
```

2. Start the development server:

```powershell
uv run uvicorn src.main:app --reload
```

The API is accessible at `http://127.0.0.1:8000`.
The API documentation is located at `http://127.0.0.1:8000/docs`.

## Quality Checks and Tests

Run the code style checks with Ruff:

```powershell
uv sync --extra dev
uv run ruff check .
```

Run the test suite with pytest:

```powershell
uv run pytest
```

You can also run tests for specific files:

```powershell
uv run pytest src/tests/routes/connections.py
```

Run pytest coverage:

```powershell
uv run --with pytest-cov pytest --cov=./src --cov-report=term-missing
```