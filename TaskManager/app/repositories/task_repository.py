import json
import os
from app.entities.task import Task


class TaskRepository:
    def __init__(self):
        self.file = "app/data/tasks.json"
        os.makedirs("app/data", exist_ok=True)
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def get_all(self):
        with open(self.file) as f:
            return [Task.from_dict(x) for x in json.load(f)]

    def save_all(self, tasks):
        with open(self.file, "w") as f:
            json.dump([t.to_dict() for t in tasks], f, indent=4)

    def add(self, task):
        tasks = self.get_all()
        tasks.append(task)
        self.save_all(tasks)

    def delete(self, title):
        tasks = self.get_all()
        tasks = [t for t in tasks if t.title != title]
        self.save_all(tasks)

    def find(self, title):
        tasks = self.get_all()
        for t in tasks:
            if t.title == title:
                return t
        return None