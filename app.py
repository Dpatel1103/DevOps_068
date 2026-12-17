from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []
next_id = 1


@app.get("/")
def health_check():
    """Return a simple status message confirming the API is running."""
    return jsonify({"status": "ok", "service": "task-tracker-api"})


@app.get("/tasks")
def list_tasks():
    """Return all tracked tasks."""
    return jsonify({"tasks": tasks})


@app.post("/tasks")
def create_task():
    """Create a new task from a JSON payload containing a title."""
    global next_id
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Field 'title' is required"}), 400

    task = {
        "id": next_id,
        "title": title,
        "completed": bool(data.get("completed", False)),
    }
    next_id += 1
    tasks.append(task)
    return jsonify(task), 201


@app.patch("/tasks/<int:task_id>")
def update_task(task_id: int):
    """Update an existing task's title or completion status."""
    data = request.get_json(silent=True) or {}
    for task in tasks:
        if task["id"] == task_id:
            if "title" in data:
                title = (data["title"] or "").strip()
                if not title:
                    return jsonify({"error": "Field 'title' cannot be empty"}), 400
                task["title"] = title
            if "completed" in data:
                task["completed"] = bool(data["completed"])
            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


@app.delete("/tasks/<int:task_id>")
def delete_task(task_id: int):
    """Delete a task by its ID."""
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(index)
            return jsonify({"deleted": removed})

    return jsonify({"error": "Task not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
