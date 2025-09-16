

class Task:
    def __init__(self, title, description, status, active):
        self.title = title
        self.description = description
        self.status = status
        self.active = active

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "active": self.active,
        }

