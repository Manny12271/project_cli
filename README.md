# Project CLI – Python Command-Line Project Manager

A simple Python CLI tool for managing **users, projects, and tasks** with JSON-based data persistence. Built using **OOP**, **modules**, and **unittest**.

---

##  Features
- **User Management:** create & list users  
- **Project Management:** assign projects to users, set descriptions & due dates  
- **Task Management:** add tasks, assign users, mark tasks complete  
- **Persistent Storage:** all data saved in `data/*.json`

---

## 📂 Project Structure
project_cli/
├── main.py
├── models/
├── utils/
├── data/
└── tests/

---

## 🔧 Setup
```bash
git clone https://github.com/<your-username>/project_cli.git
cd project_cli

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
▶️ Usage Examples
python main.py add-user --name "Alex" --email "alex@example.com"
python main.py list-users

python main.py add-project --user "Alex" --title "CLI Tool"
python main.py list-projects --user "Alex"

python main.py add-task --project "CLI Tool" --title "Implement feature"
python main.py complete-task --project "CLI Tool" --task_id 1
python main.py list-tasks --project "CLI Tool"
🧪 Run Tests
python -m unittest discover -v
✅ Summary
This project demonstrates:
Python CLI development
Object-Oriented Programming
JSON file persistence
Automated testing
Clean, modular architecture