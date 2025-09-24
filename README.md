# Flask Todo App

A simple CRUD Todo application built with **Flask** and **SQLite**.

## Features
- Add new todos
- Update existing todos
- Delete todos
- View all todos in a Bootstrap-styled table

## Tech Stack
- Python 3.8+
- Flask
- Flask-SQLAlchemy
- SQLite
- Bootstrap 5

## Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/codexahsan/flask-todo-app.git
cd flask-todo-app
```

### 2. Create a virtual environment
```bash
python -m venv venv
# Activate (Windows CMD)
venv\Scripts\activate
# or PowerShell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```
The app will run at `http://127.0.0.1:5000/`.

## Project Structure
```
flask-todo-app/
│── app.py              # Main Flask application
│── requirements.txt    # Project dependencies
│── templates/          # HTML templates (Jinja2)
│   │── base.html
│   │── index.html
│   └── update.html
│── instance/           # Database storage (ignored in git)
│── README.md
└── .gitignore
```

## Notes
- The database file (`todo.db`) is created automatically on first run.
- The `instance/` folder is used to store the SQLite DB and is git-ignored.

## License
This project is licensed under the MIT License.
