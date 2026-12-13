import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)


def get_db():
    return sqlite3.connect("tasks.db")


@app.route("/")
def home():
    return "Hello, task manager!"


@app.route("/tasks")
def tasks():
    db = get_db()
    rows = db.execute("SELECT id, title, done FROM tasks").fetchall()
    db.close()
    return jsonify([{"id": r[0], "title": r[1], "done": bool(r[2])} for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
    