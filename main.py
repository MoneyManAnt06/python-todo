from services.task_service import TaskService
from cli.cli import CLI

if __name__ == "__main__":
    service = TaskService()
    app = CLI(service)
    app.run()
    