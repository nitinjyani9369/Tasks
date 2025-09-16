from app.managers.task import Task


class TasksStorage:
    def __init__(self):
        self.storage = []

#     def add(self, title, description):
#         task = Task(self.counter, title, description, status=False, active=True)
#         self.storage.append(task)
#         self.counter += 1
#         return task
#
#     def get_all(self):
#         return [task.to_dict() for task in self.storage]
#
#     def get_by_id(self, task_id):
#         return next((t for t in self.storage if t.id == task_id), None)
#
#     def update(self, task_id, data):
#         task = self.get_by_id(task_id)
#         if not task:
#             return None
#         if "title" in data:
#             task.title = data["title"]
#         if "description" in data:
#             task.description = data["description"]
#         if "status" in data:
#             task.status = data["status"]
#         if "active" in data:
#             task.active = data["active"]
#         return task
#
#     def delete(self, task_id):
#         task = self.get_by_id(task_id)
#         if not task:
#             return False
#         self.storage = [t for t in self.storage if t.id != task_id]
#         return True
#
#
# # ✅ Global instance
Tasks = TasksStorage()
