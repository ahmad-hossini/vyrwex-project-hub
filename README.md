# TaskFlow

TaskFlow is a simple, robust task management backend built with FastAPI, SQLAlchemy, and SQLite.

## Installation

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install fastapi uvicorn sqlalchemy pydantic
```

## Running the API

```bash
uvicorn main:app --reload
```

## Testing

```bash
pip install pytest httpx
pytest
```

Swagger UI is available at `/docs` when the app is running.