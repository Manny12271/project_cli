# models/task.py
class Task:
    _id_counter = 1

    def __init__(self, title, status="pending", assigned_to=None):
        """
        title: str
        status: "pending" | "complete"
        assigned_to: username string or None
        """
        self.id = Task._id_counter
        Task._id_counter += 1
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    def mark_complete(self):
        """Mark this task as complete."""
        self.status = "complete"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        t = cls(
            data.get("title", ""),
            data.get("status", "pending"),
            data.get("assigned_to"),
        )
        t.id = data.get("id", t.id)
        cls._id_counter = max(cls._id_counter, t.id + 1)
        return t

    def __str__(self):
        return f"[{self.status}] {self.title} (id:{self.id}) assigned_to: {self.assigned_to}"
