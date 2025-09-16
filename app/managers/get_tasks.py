from app.managers.storage import Tasks


class GetTasks:

    def __init__(self, storage):
        self.storage = storage

    async def list_tasks(self):
        return [task.to_dict() for task in self.storage.storage if task.active]
