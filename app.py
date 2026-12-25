import flask
import sqlite3
from pathlib import Path

app = flask.Flask(__name__)
app.config["SECRET_KEY"] = "change-this-secret-key-before-deployment"
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "tasks.db"


def get_db_connection():
    """Open a SQLite connection and return rows as dictionary-like objects."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the tasks table if it does not already exist."""
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


@app.route("/")
def index():
    with get_db_connection() as conn:
        tasks = conn.execute(
            "SELECT id, title, completed, created_at FROM tasks ORDER BY completed ASC, id DESC"
        ).fetchall()
    return flask.render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = flask.request.form.get("title", "").strip()

    if not title:
        flask.flash("Please enter a task before adding it.", "error")
    elif len(title) > 120:
        flask.flash("Task must be 120 characters or fewer.", "error")
    else:
        with get_db_connection() as conn:
            conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
            conn.commit()
        flask.flash("Task added successfully.", "success")

    return flask.redirect(flask.url_for("index"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    with get_db_connection() as conn:
        task = conn.execute("SELECT id, completed FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task is None:
            flask.flash("That task was not found.", "error")
        else:
            new_status = 0 if task["completed"] else 1
            conn.execute("UPDATE tasks SET completed = ? WHERE id = ?", (new_status, task_id))
            conn.commit()
            flask.flash("Task status updated.", "success")
    return flask.redirect(flask.url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
    if cursor.rowcount:
        flask.flash("Task deleted.", "success")
    else:
        flask.flash("That task was not found.", "error")
    return flask.redirect(flask.url_for("index"))


@app.route("/api/tasks", methods=["GET"])
def api_tasks():
    with get_db_connection() as conn:
        tasks = conn.execute(
            "SELECT id, title, completed, created_at FROM tasks ORDER BY id"
        ).fetchall()
    return flask.jsonify([
        {
            "id": task["id"],
            "title": task["title"],
            "completed": bool(task["completed"]),
            "created_at": task["created_at"]
        }
        for task in tasks
    ])


@app.errorhandler(404)
def page_not_found(_error):
    return flask.render_template("404.html"), 404


# Create the database/table automatically when the application starts.
init_db()

if __name__ == "__main__":
    app.run(debug=True)
