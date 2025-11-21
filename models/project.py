# models/project.py
from models.task import Task


class Project:
    _id_counter = 1

    def __init__(self, title, description="", due_date=None):
        """
        due_date: string YYYY-MM-DD or None
        """
        self.id = Project._id_counter
        Project._id_counter += 1
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        """Add a Task instance to this project."""
        if isinstance(task, Task):
            self.tasks.append(task)

    def get_task_by_id(self, task_id):
        for t in self.tasks:
            if t.id == task_id:
                return t
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        p = cls(data.get("title", ""), data.get(
            "description", ""), data.get("due_date"))
        p.id = data.get("id", p.id)
        cls._id_counter = max(cls._id_counter, p.id + 1)
        for tdata in data.get("tasks", []):
            p.add_task(Task.from_dict(tdata))
        return p

    def __str__(self):
        return f"Project '{self.title}' (id:{self.id}) due:{self.due_date} tasks:{len(self.tasks)}"
