import sqlite3
import pytest
from task_list import add_task, mark_done


@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE tasks (id INTEGER PRIMARY KEY, "
        "title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)"
    )
    return conn


def test_add_task(db):
    add_task(db, "Learn Python")
    rows = db.execute("SELECT title, done FROM tasks").fetchall()
    assert rows == [("Learn Python", 0)]


def test_mark_done(db):
    add_task(db, "Learn Python")
    assert mark_done(db, 1) is True
    assert db.execute("SELECT done FROM tasks").fetchone()[0] == 1


def test_mark_done_missing_task(db):
    assert mark_done(db, 999) is False
    