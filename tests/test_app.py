import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Ensure the project root is importable when running `pytest` directly in CI.
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import app as app_module  # noqa: E402

client = TestClient(app_module.app)


@pytest.fixture(autouse=True)
def reset_tasks():
    """Reset in-memory task storage before each test for isolation."""
    app_module.tasks.clear()
    app_module.task_id_counter = 1


def test_home():
    """Verify the home endpoint returns the welcome message."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Task Tracker API"}


def test_create_task():
    """Verify creating a task stores and returns the new task."""
    payload = {
        "title": "Write CI workflow",
        "description": "Configure GitHub Actions with pytest",
        "completed": False,
    }
    response = client.post("/tasks", json=payload)
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "title": "Write CI workflow",
        "description": "Configure GitHub Actions with pytest",
        "completed": False,
    }


def test_get_all_tasks():
    """Verify getting all tasks returns every created task."""
    client.post(
        "/tasks",
        json={"title": "Task 1", "description": "First task"},
    )
    client.post(
        "/tasks",
        json={"title": "Task 2", "description": "Second task", "completed": True},
    )

    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"
    assert data[1]["completed"] is True


def test_get_nonexistent_task_returns_404():
    """Verify requesting a missing task ID returns HTTP 404."""
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}
