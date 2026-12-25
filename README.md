# Flask To-Do App (SQLite)

A beginner-friendly Flask web application that lets users add, view, complete/undo, and delete tasks. Tasks are stored permanently in a local SQLite database.

## Features

- Add tasks with input validation (required, maximum 120 characters).
- View all tasks and their pending/completed status.
- Mark tasks complete or undo completion.
- Delete tasks.
- Friendly success and error messages.
- JSON API at `GET /api/tasks`.
- SQLite database and table are created automatically.

## Requirements

- Python 3.10 or newer
- Visual Studio Code (recommended)

## Setup in VS Code

1. Download and extract the ZIP file.
2. Open the extracted `flask_todo_app` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Create a virtual environment:

   **Windows**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install Flask:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Start the app:
   ```bash
   python app.py
   ```
7. Open the address printed in the terminal, usually `http://127.0.0.1:5000`.

## How to use

- Enter a task and select **Add task**.
- Select **Complete** to mark it complete. Select **Undo** to make it pending again.
- Select **Delete** to remove a task.
- Stop the server with `Ctrl + C` in the terminal.

## JSON API

Open `http://127.0.0.1:5000/api/tasks` in your browser. It returns all tasks as JSON, for example:

```json
[
  {
    "id": 1,
    "title": "Complete Python assignment",
    "completed": false,
    "created_at": "2026-12-25 12:00:00"
  }
]
```

The exact ID and timestamp depend on your database.

## Project structure

```text
flask_todo_app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   └── 404.html
├── static/
│   └── style.css
└── screenshots/
    └── (save your screenshots here)
```

`tasks.db` is generated automatically the first time the app runs. It is excluded from Git because it is a local runtime database.

## Screenshots for submission

Run the app and capture:
1. The home page with at least two tasks.
2. A completed task.
3. The JSON response at `/api/tasks`.

Save the images in the `screenshots/` folder. Update this README with the screenshots if your instructor requires embedded images.

## GitHub submission

From the project folder:

```bash
git init
git add .
git commit -m "Complete Flask SQLite to-do app"
```

Create a new empty repository on GitHub, then connect and push it using the commands GitHub shows. Do not upload `.venv/` or your local `tasks.db`.

## Notes

For a public deployment, set a strong secret key using an environment variable and turn off Flask debug mode. This starter project uses a development configuration for local coursework.
