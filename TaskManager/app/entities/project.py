class Project:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "name": self.name,
            "tasks": [t.to_dict() for t in self.tasks]
        }

    @staticmethod
    def from_dict(data):
        from app.entities.task import Task
        p = Project(data["name"])
        p.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return p