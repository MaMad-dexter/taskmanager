from flask import Flask, request, jsonify
from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService

app = Flask(__name__)

service = TaskService(TaskRepository())

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify([t.to_dict() for t in service.get_all()])

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.json
    t = service.create(data["title"], data["description"])
    return jsonify(t.to_dict())