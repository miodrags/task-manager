import sqlite3


def add_task(db, title):
    db.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    db.commit()


def show_tasks(db):
    for task_id, title, done in db.execute("SELECT id, title, done FROM tasks"):
        print(task_id, "[x]" if done else "[ ]", title)


def mark_done(db, task_id):
    cursor = db.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    db.commit()
    return cursor.rowcount > 0   # True if a task was actually changed
def delete(db, task_id):
    cursor= db.execute("DELETE FROM tasks WHERE id = ?",(task_id,))
    db.commit()
    return cursor.rowcount > 0   # True if a task was actually changed

def main():
    db = sqlite3.connect("tasks.db")
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id    INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            done  INTEGER NOT NULL DEFAULT 0
        )
    """)

    while True:
        choice = input("\n1) Add  2) List  3) Mark done  4) Quit  5) Delete: ")

        if choice == "1":
            title = input("Task: ").strip()
            if title:
                add_task(db, title)
            else:
                print("The task cannot be empty.")
        elif choice == "2":
            show_tasks(db)
        elif choice == "3":
            try:
                task_id = int(input("Task number: "))
            except ValueError:
                print("Please enter a number.")
                continue
            if not mark_done(db, task_id):
                print("No such task.")
        elif choice == "4":
            break
        elif choice == "5":
            try:
                task_id = int(input("Task number: "))
            except ValueError:
                print("Please enter a number.")
                continue
            if not delete(db, task_id):
                print("No such task.")
        else:
            print("Invalid option.")

    db.close()


if __name__ == "__main__":
    main()