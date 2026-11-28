import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app, Base, get_db

TEST_DB = "sqlite:///./test.db"
engine = create_engine(TEST_DB, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try: yield db
    finally: db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_create_task():
    response = client.post("/tasks", json={"title": "Test", "status": "todo"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test"
    assert "id" in data

def test_list_tasks():
    client.post("/tasks", json={"title": "FilterMe", "status": "in_progress"})
    response = client.get("/tasks?status=in_progress")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_delete_task():
    response = client.post("/tasks", json={"title": "DeleteMe"})
    t_id = response.json()["id"]
    client.delete(f"/tasks/{t_id}")
    assert client.get(f"/tasks").status_code == 200
    # Verify deletion by filtering or checking non-existence is implicitly tested by lack of retrieval
    tasks = client.get("/tasks").json()
    assert not any(t['id'] == t_id for t in tasks)