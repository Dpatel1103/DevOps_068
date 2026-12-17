# DevOps_068 — Task Tracker API

A minimal REST API built with FastAPI for creating, listing, updating, and deleting tasks.

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the server:
   ```powershell
   uvicorn app:app --reload
   ```
4. Run automated tests:
   ```powershell
   pytest -v
   ```

## Endpoints

- `GET /` — Health check / welcome message
- `GET /tasks` — List all tasks
- `POST /tasks` — Create a task (`{"title": "...", "description": "...", "completed": false}`)
- `GET /tasks/{task_id}` — Get a task by ID
- `PUT /tasks/{task_id}` — Update a task
- `DELETE /tasks/{task_id}` — Delete a task
