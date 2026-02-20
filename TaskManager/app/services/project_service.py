from app.entities.project import Project


class ProjectService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, name):
        project = Project(name)
        self.repo.add(project)
        return project

    def get_all(self):
        return self.repo.get_all()

    def add_task_to_project(self, project_name, task):
        project = self.repo.find(project_name)
        if project:
            project.add_task(task)
            projects = self.repo.get_all()
            self.repo.save_all(projects)
            return project
        return None