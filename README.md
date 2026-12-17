# Task Manager

A small task manager built while learning Python backend development.
It started as a console app and grew into a Flask web app with an SQLite database.

## Features

- Add tasks
- List tasks
- Mark tasks as done
- Console version (`task_list.py`) and web version (`app.py`)
- JSON endpoint at `/tasks`
- Automated tests with pytest

## Tech

Python 3, Flask, SQLite (`sqlite3`), pytest, Git

## Run it

```
py -m pip install flask pytest
py app.py
```

Then open http://127.0.0.1:5000

The console version:

```
py task_list.py
```

## Run the tests

```
py -m pytest
```

## What I learned

- Parameterised SQL queries and keeping database code in small functions
- Flask routes, templates and POST forms
- Testing with an in-memory database and Flask's test client
- Working with Git and GitHub

## Next steps

- `requirements.txt` and a virtual environment
- Docker
- PostgreSQL instead of SQLite
- GitHub Actions to run the tests automatically
  
