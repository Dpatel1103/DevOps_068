# Task Tracker API

A minimal REST API built with Flask for creating, listing, updating, and deleting tasks.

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
   python app.py
   ```

## Endpoints

- `GET /` — Health check
- `GET /tasks` — List all tasks
- `POST /tasks` — Create a task (`{"title": "..."}`)
- `PATCH /tasks/<id>` — Update a task (`{"title": "...", "completed": true}`)
- `DELETE /tasks/<id>` — Delete a task
