from datetime import datetime

class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = "todo"
        self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return self.__dict__

    @staticmethod
    def from_dict(data):
        t = Task(data["title"], data["description"])
        t.status = data["status"]
        t.created_at = data["created_at"]
        return t