from app.entities.task import Task


class TaskService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, title, description):
        task = Task(title, description)
        self.repo.add(task)
        return task

    def get_all(self):
        return self.repo.get_all()

    def delete(self, title):
        self.repo.delete(title)

    def update_status(self, title, status):
        task = self.repo.find(title)
        if task:
            task.status = status
            tasks = self.repo.get_all()
            self.repo.save_all(tasks)
            return task
        return None