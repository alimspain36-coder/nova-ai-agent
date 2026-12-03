
class NovaTaskManager:

    def __init__(self):
        self.tasks = []

    def create_task(self, task):
        new_task = {
            "id": len(self.tasks) + 1,
            "task": task,
            "status": "pending"
        }

        self.tasks.append(new_task)
        return new_task

    def get_tasks(self):
        return self.tasks

    def complete_task(self, task_id):
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = "completed"
                return task

        return {"error": "Task not found"}
