from enum import Enum
from datetime import datetime
import uuid


class TaskStatus(Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class Task:
    def __init__(self, title: str, description: str, deadline: datetime):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.deadline = deadline
        self.status = TaskStatus.TODO
        self.created_at = datetime.now()

    def mark_done(self):
        self.status = TaskStatus.DONE

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "deadline": self.deadline.isoformat(),
            "status": self.status.value,
            "created_at": self.created_at.isoformat()
        }

    @staticmethod
    def from_dict(data: dict) -> "Task":
        from datetime import datetime, timedelta

        deadline_str = data.get("deadline")

        if deadline_str:
            deadline = datetime.fromisoformat(deadline_str)
        else:
            # якщо дедлайну не було — ставимо +7 днів
            deadline = datetime.now() + timedelta(days=7)

        task = Task(
            data["title"],
            data["description"],
            deadline
        )

        task.id = data["id"]
        task.status = TaskStatus(data["status"])
        task.created_at = datetime.fromisoformat(data["created_at"])
        return task