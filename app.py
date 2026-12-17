from flask import Flask, jsonify, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
app.config["DB_PATH"] = "tasks.db"


def get_db():
    conn = sqlite3.connect(app.config["DB_PATH"])
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    conn = get_db()
    tasks = conn.execute("SELECT id, title, done FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"].strip()
    if title:
        conn = get_db()
        conn.execute("INSERT INTO tasks (title, done) VALUES (?, 0)", (title,))
        conn.commit()
        conn.close()
    return redirect(url_for("index"))
@app.route("/done/<int:task_id>", methods=["POST"])
def done(task_id):
    conn = get_db()
    conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/tasks")
def tasks():
    db = get_db()
    rows = db.execute("SELECT id, title, done FROM tasks").fetchall()
    db.close()
    return jsonify([{"id": r[0], "title": r[1], "done": bool(r[2])} for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
    