from datetime import datetime
class CLI:
    def __init__(self, task_service):
        self.task_service = task_service

    def show_menu(self):
        print("\n1. Create task")
        print("2. Show tasks")
        print("3. Mark task as done")
        print("4. Delete task (only DONE)")
        print("0. Exit")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Choose: ")

            if choice == "1":
                title = input("Title: ")
                description = input("Description: ")
                deadline_str = input("Deadline (YYYY-MM-DD): ")
                deadline = datetime.strptime(deadline_str, "%Y-%m-%d")
                self.task_service.create_task(title, description, deadline)


            elif choice == "2":

                for task in self.task_service.get_all_tasks():
                    print(

                        f"\nID: {task.id}"

                        f"\nTitle: {task.title}"

                        f"\nDescription: {task.description}"

                        f"\nStatus: {task.status.value}"

                        f"\nDeadline: {task.deadline.date()}"

                        f"\n{'-' * 30}"

                    )

            elif choice == "3":
                task_id = input("Task ID: ")
                if not self.task_service.mark_task_done(task_id):
                    print("Task not found")
            elif choice == "4":
                task_id = input("Task ID: ")
                if self.task_service.delete_task(task_id):
                    print("Task deleted")
                else:
                    print("You can delete only DONE tasks or task not found")
            elif choice == "0":
                break