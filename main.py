# main.py
import argparse
from rich.console import Console
from utils.file_manager import load_json, save_json
from models.user import User
from models.project import Project
from models.task import Task

console = Console()

USERS_FILE = "data/users.json"


def load_users():
    data = load_json(USERS_FILE)
    return [User.from_dict(u) for u in data]


def save_users(users):
    save_json(USERS_FILE, [u.to_dict() for u in users])


def find_user(users, name):
    for u in users:
        if u.name == name:
            return u
    return None


def find_project(users, project_title):
    for u in users:
        for p in u.projects:
            if p.title == project_title:
                return p, u
    return None, None


def build_parser():
    parser = argparse.ArgumentParser(description="Project Management CLI")
    sub = parser.add_subparsers(dest="command")

    # add-user
    p = sub.add_parser("add-user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", required=True)

    # list-users
    sub.add_parser("list-users")

    # add-project
    p = sub.add_parser("add-project")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--due_date", default="")

    # list-projects
    p = sub.add_parser("list-projects")
    p.add_argument("--user", required=True)

    # add-task
    p = sub.add_parser("add-task")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--assigned_to", default=None)

    # list-tasks
    p = sub.add_parser("list-tasks")
    p.add_argument("--project", required=True)

    # complete-task
    p = sub.add_parser("complete-task")
    p.add_argument("--project", required=True)
    p.add_argument("--task_id", type=int, required=True)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    users = load_users()

    if args.command == "add-user":
        if find_user(users, args.name):
            console.print(f"[red]User '{args.name}' already exists[/red]")
            return
        u = User(args.name, args.email)
        users.append(u)
        save_users(users)
        console.print(f"[green]User '{args.name}' created[/green]")

    elif args.command == "list-users":
        if not users:
            console.print("[yellow]No users found[/yellow]")
            return
        for u in users:
            console.print(u)

    elif args.command == "add-project":
        user = find_user(users, args.user)
        if not user:
            console.print(f"[red]User '{args.user}' not found[/red]")
            return
        if user.get_project_by_title(args.title):
            console.print(
                f"[red]Project '{args.title}' already exists for user '{user.name}'[/red]")
            return
        p = Project(args.title, args.description, args.due_date or None)
        user.add_project(p)
        save_users(users)
        console.print(
            f"[green]Project '{p.title}' added to user '{user.name}'[/green]")

    elif args.command == "list-projects":
        user = find_user(users, args.user)
        if not user:
            console.print(f"[red]User '{args.user}' not found[/red]")
            return
        if not user.projects:
            console.print(
                f"[yellow]User '{user.name}' has no projects[/yellow]")
            return
        for p in user.projects:
            console.print(p)

    elif args.command == "add-task":
        project, owner = find_project(users, args.project)
        if not project:
            console.print(f"[red]Project '{args.project}' not found[/red]")
            return
        task = Task(args.title, assigned_to=args.assigned_to)
        project.add_task(task)
        save_users(users)
        console.print(
            f"[green]Task '{task.title}' added to project '{project.title}'[/green]")

    elif args.command == "list-tasks":
        project, owner = find_project(users, args.project)
        if not project:
            console.print(f"[red]Project '{args.project}' not found[/red]")
            return
        if not project.tasks:
            console.print(
                f"[yellow]No tasks for project '{project.title}'[/yellow]")
            return
        for t in project.tasks:
            console.print(t)

    elif args.command == "complete-task":
        project, owner = find_project(users, args.project)
        if not project:
            console.print(f"[red]Project '{args.project}' not found[/red]")
            return
        t = project.get_task_by_id(args.task_id)
        if not t:
            console.print(
                f"[red]Task ID {args.task_id} not found in project '{project.title}'[/red]")
            return
        t.mark_complete()
        save_users(users)
        console.print(
            f"[green]Task '{t.title}' (id:{t.id}) marked complete[/green]")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
