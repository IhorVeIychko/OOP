from models.task import Task, TaskStatus


class TaskService:
    def __init__(self, storage):
        self.storage = storage
        self.tasks = self.storage.load_tasks()

    def create_task(self, title: str, description: str, deadline):
        task = Task(title, description, deadline)
        self.tasks.append(task)
        self.storage.save_tasks(self.tasks)

    def get_all_tasks(self):
        return self.tasks

    def mark_task_done(self, task_id: str):
        for task in self.tasks:
            if task.id == task_id:
                task.mark_done()
                self.storage.save_tasks(self.tasks)
                return True
        return False

    def delete_task(self, task_id: str) -> bool:
        for task in self.tasks:
            if task.id == task_id:
                if task.status != TaskStatus.DONE:
                    return False
                self.tasks.remove(task)
                self.storage.save_tasks(self.tasks)
                return True
        return False