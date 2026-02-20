from app.entities.board import Board


class BoardService:
    def __init__(self, repo):
        self.repo = repo

    def create(self, name):
        board = Board(name)
        self.repo.add(board)
        return board

    def get_all(self):
        return self.repo.get_all()

    def add_project_to_board(self, board_name, project):
        board = self.repo.find(board_name)
        if board:
            board.add_project(project)
            boards = self.repo.get_all()
            self.repo.save_all(boards)
            return board
        return None