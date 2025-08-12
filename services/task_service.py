import json
import os
from tasks.task import Task

class TaskService:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                return [Task.from_dict(t) for t in data]
        return []

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def list_tasks(self):
        return sorted(self.tasks, key=lambda t: t.priority)

    def add_task(self, title, priority=3):
        task = Task(title=title, priority=priority)
        self.tasks.append(task)
        self.save_tasks()
        return task

    def complete_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.completed = True
                self.save_tasks()
                return task
        return None
