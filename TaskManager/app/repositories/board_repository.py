import json
import os
from app.entities.board import Board
from app.entities.project import Project


class BoardRepository:
    def __init__(self):
        self.file = "app/data/boards.json"
        os.makedirs("app/data", exist_ok=True)
        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def get_all(self):
        with open(self.file) as f:
            data = json.load(f)
            boards = []
            for b in data:
                board = Board(b["name"])
                board.projects = [Project.from_dict(p) for p in b["projects"]]
                boards.append(board)
            return boards

    def save_all(self, boards):
        data = []
        for b in boards:
            data.append({
                "name": b.name,
                "projects": [p.to_dict() for p in b.projects]
            })

        with open(self.file, "w") as f:
            json.dump(data, f, indent=4)

    def add(self, board):
        boards = self.get_all()
        boards.append(board)
        self.save_all(boards)

    def find(self, name):
        for b in self.get_all():
            if b.name == name:
                return b
        return None