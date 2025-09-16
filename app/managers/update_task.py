from sanic import json

from app.managers.storage import Tasks


class UpdateTask:

    def __init__(self, id, storage):
        self.id = id
        self.storage = storage

    async def update_task(self, title, description, status):
        task = self.storage.storage[self.id - 1]
        if task is None:
            return json({"error": "Task not found"})

        task.title = title
        task.description = description
        task.status = status

        self.storage.storage[self.id - 1] = task

        return task.to_dict()
