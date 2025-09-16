from sanic import json

from app.managers.storage import Tasks


class DeleteTask:

    def __init__(self, storage, id):
        self.storage = storage
        self.id = id

    async def delete_task(self):
        task = self.storage.storage[self.id - 1]
        if task is None:
            return json({"error": "Task not found"})
        task.active = False
        self.storage.storage[self.id - 1] = task

        return json({"message": "Task deleted successfully"})
