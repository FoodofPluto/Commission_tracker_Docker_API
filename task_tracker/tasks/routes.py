from flask import jsonify
from task_tracker.models import Task, User


@tasks_bp.get("/tasks/health")
def tasks_health():
    return jsonify({"status": "ok"}), 200