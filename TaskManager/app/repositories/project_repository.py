import json
import os
from app.entities.project import Project


class ProjectRepository:
    def __init__(self):
        self.file = "app/data/projects.json"
        os.makedirs("app/data", exist_ok=True)
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def get_all(self):
        with open(self.file) as f:
            return [Project.from_dict(x) for x in json.load(f)]

    def save_all(self, projects):
        with open(self.file, "w") as f:
            json.dump([p.to_dict() for p in projects], f, indent=4)

    def add(self, project):
        projects = self.get_all()
        projects.append(project)
        self.save_all(projects)

    def find(self, name):
        for p in self.get_all():
            if p.name == name:
                return p
        return None