from services.storage_service import StorageService
from services.task_service import TaskService
from ui.cli import CLI


def main():
    storage = StorageService("data/tasks.json")
    task_service = TaskService(storage)
    cli = CLI(task_service)
    cli.run()


if __name__ == "__main__":
    main()
