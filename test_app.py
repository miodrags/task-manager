import sqlite3

import pytest

from app import app


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test.db"
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE tasks ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "title TEXT NOT NULL, "
        "done INTEGER NOT NULL DEFAULT 0)"
    )
    conn.commit()
    conn.close()

    app.config["DB_PATH"] = str(db_path)
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index_empty(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"No tasks yet." in response.data


def test_add_task(client):
    response = client.post("/add", data={"title": "Learn Flask"})
    assert response.status_code == 302  # redirect

    response = client.get("/tasks")
    tasks = response.get_json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Learn Flask"
    assert tasks[0]["done"] is False


def test_add_empty_title_is_ignored(client):
    client.post("/add", data={"title": "   "})
    assert client.get("/tasks").get_json() == []


def test_mark_done(client):
    client.post("/add", data={"title": "Write tests"})
    task_id = client.get("/tasks").get_json()[0]["id"]

    client.post(f"/done/{task_id}")

    assert client.get("/tasks").get_json()[0]["done"] is True