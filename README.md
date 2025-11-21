1. Project CLI – Command-Line Project Management Tool
A Python-based Command-Line Interface (CLI) application that allows administrators and developers to manage users, projects, and tasks using an object-oriented structure with data persistence.
This tool simulates a multi-user project tracker system and showcases Python CLI development, OOP, file I/O, external packages, modules, and automated testing.
2. Features
~User Management
Create users with name & email
View all registered users
Persist users to JSON
~Project Management
Assign projects to specific users
Add descriptions & due dates
List projects by user
JSON persistence
~Task Management
Add tasks to projects
Assign tasks to users
Mark tasks as complete
List all tasks for a project

3. Project Structure
project_cli/
│
├── main.py               # CLI entry point
│
├── models/
│   ├── user.py
│   ├── project.py
│   ├── task.py
│   └── __init__.py
│
├── utils/
│   ├── file_manager.py
│   └── __init__.py
│
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
│
├── tests/
│   ├── test_models.py
│   └── __init__.py
│
├── requirements.txt
└── README.md

Installation & Setup
1. Clone the repository:
git clone https://github.com/<your-username>/<your-repo>.git
cd project_cli
2. Create & activate a virtual environment:
Mac/Linux
python3 -m venv venv
source venv/bin/activate
Windows
python -m venv venv
venv\Scripts\activate
3. Install dependencies:
pip install -r requirements.txt
▶️ Running the CLI
Use python main.py followed by any command.

4. CLI Command Examples
~Add a user
python main.py add-user --name "Alex" --email "alex@example.com"
~List users
python main.py list-users
📁 Add a project to a user
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a CLI" --due_date "2025-12-01"
~List projects for user
python main.py list-projects --user "Alex"
~Add a task
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned_to "Alex"
~Mark a task complete
python main.py complete-task --project "CLI Tool" --task_id 1
~List tasks for a project
python main.py list-tasks --project "CLI Tool"
~Running Tests
To run all tests:
python -m unittest discover -v
All tests live in the tests/ folder.

5. Data Persistence
All data is saved automatically to:
data/users.json
data/projects.json
data/tasks.json

The app loads these files at startup and saves after every change.

Design Overview
Object Relationships
User → Projects (one-to-many)
Project → Tasks (one-to-many)
Each class includes:
Instance methods
Class methods for rebuilding objects from JSON
to_dict() and from_dict()
ID auto-increment logic

(Known Issues)
No duplicate-name conflict checking for users or projects
No automated date validation beyond successful parsing
CLI expects exact names for users/projects when searching
These limitations are acceptable for this lab.

Conclusion
This project demonstrates:
Python CLI development
Object-oriented programming
File I/O with JSON
External package integration
Automated testing
Code organization with modules
Real-world debugging