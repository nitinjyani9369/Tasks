from app.managers.task import Task


class CreateTask:

    def __init__(self, title, description, storage):
        self.title = title
        self.description = description
        self.storage = storage

    async def create_task(self):
        task = Task(self.title, self.description, status="created", active=True)
        self.storage.storage.append(task)
        return task.to_dict()
