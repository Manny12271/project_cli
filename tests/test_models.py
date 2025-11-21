# tests/test_models.py
import unittest
from models.user import User
from models.project import Project
from models.task import Task


class TestModels(unittest.TestCase):
    def test_user_project_task_flow(self):
        u = User("TestUser", "t@example.com")
        p = Project("TestProject", "desc", "2025-12-31")
        u.add_project(p)
        self.assertEqual(len(u.projects), 1)
        t = Task("TestTask", assigned_to="TestUser")
        p.add_task(t)
        self.assertEqual(len(p.tasks), 1)
        self.assertEqual(p.get_task_by_id(t.id).title, "TestTask")
        t.mark_complete()
        self.assertEqual(t.status, "complete")


if __name__ == "__main__":
    unittest.main()
