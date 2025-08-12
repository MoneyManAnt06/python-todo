import uuid
from datetime import datetime

class Task:
    def __init__(self, title, priority):
        self.id = str(uuid.uuid4())
        self.title = title
        self.priority = priority
        self.created_at = datetime.now()
        self.completed = False

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "created_at": self.created_at.isoformat(),
            "completed": self.completed
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["title"], data["priority"])
        task.id = data["id"]
        task.created_at = datetime.fromisoformat(data["created_at"])
        task.completed = data["completed"]
        return task