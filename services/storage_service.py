import json
from models.task import Task


class StorageService:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def load_tasks(self) -> list[Task]:
        try:
            with open(self.filepath, "r") as file:
                data = json.load(file)
                return [Task.from_dict(item) for item in data]
        except FileNotFoundError:
            return []

    def save_tasks(self, tasks: list[Task]) -> None:
        with open(self.filepath, "w") as file:
            json.dump([task.to_dict() for task in tasks], file, indent=4)