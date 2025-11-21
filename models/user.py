# models/user.py
from models.project import Project


class User:
    _id_counter = 1

    def __init__(self, name, email):
        self.id = User._id_counter
        User._id_counter += 1
        self.name = name
        self.email = email
        self.projects = []

    def add_project(self, project):
        """Attach a Project instance to this user."""
        if isinstance(project, Project):
            self.projects.append(project)

    def get_project_by_title(self, title):
        for p in self.projects:
            if p.title == title:
                return p
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        u = cls(data.get("name", ""), data.get("email", ""))
        u.id = data.get("id", u.id)
        cls._id_counter = max(cls._id_counter, u.id + 1)
        for pdata in data.get("projects", []):
            u.add_project(Project.from_dict(pdata))
        return u

    def __str__(self):
        return f"User '{self.name}' (id:{self.id}) email:{self.email} projects:{len(self.projects)}"
