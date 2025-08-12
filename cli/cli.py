class CLI:
    def __init__(self, task_service):
        self.task_service = task_service

    def run(self):
        while True:
            print("\n1. List tasks")
            print("2. Add task")
            print("3. Complete task")
            print("4. Exit")

            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.print_tasks(self.task_service.list_tasks())
            elif choice == "2":
                title = input("Enter task title: ").strip()
                priority = input("Enter priority (1 = High, 2 = Medium, 3 = Low): ").strip()
                if not priority.isdigit() or not (1 <= int(priority) <= 3):
                    print("Invalid priority. Must be 1, 2, or 3.")
                    continue
                self.task_service.add_task(title, int(priority))
            elif choice == "3":
                task_id = input("Enter task ID to complete: ").strip()
                self.task_service.complete_task(task_id)
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, try again.")

    def print_tasks(self, tasks):
        if not tasks:
            print("No tasks found.")
            return
        for task in tasks:
            print(
                f"{task.title} "
                f"(ID: {task.id}, Priority: {task.priority}, "
                f"Created: {task.created_at}, Completed: {task.completed})"
            )
