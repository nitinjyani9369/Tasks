from app.managers.task import Task


class TasksStorage:
    def __init__(self):
        self.storage = []


Tasks = TasksStorage()
