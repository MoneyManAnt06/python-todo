from dataclasses import dataclass, field
from datetime import datetime
import uuid

@dataclass
class Task:
    title: str
    priority: int = 3
    completed: bool = False
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def __post_init__(self):
        if not (1 <= self.priority <= 3):
            raise ValueError("Priority must be an integer between 1 (high) and 3 (low).")

    def to_dict(self):
        return {
            "title": self.title,
            "priority": self.priority,
            "completed": self.completed,
            "id": self.id,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            priority=data["priority"],
            completed=data["completed"],
            id=data["id"],
            created_at=data["created_at"]
        )
