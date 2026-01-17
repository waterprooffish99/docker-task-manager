from flask import Flask, request, jsonify
from db import init_db, get_connection

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    return {"status": "Task Manager API running"}

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    if not data or "title" not in data:
        return {"error": "Task title is required"}, 400

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (data["title"],)
    )

    conn.commit()
    conn.close()

    return {"message": "Task created"}, 201

@app.route("/tasks", methods=["GET"])
def list_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, completed FROM tasks")
    rows = cursor.fetchall()

    conn.close()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "completed": bool(row[2])
        })

    return jsonify(tasks)

@app.route("/tasks/<int:task_id>/complete", methods=["PUT"])
def complete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return {"message": "Task marked as completed"}

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return {"message": "Task deleted"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
