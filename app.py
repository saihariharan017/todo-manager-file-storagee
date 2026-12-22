
import json
from datetime import date
from pathlib import Path

TASKS_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if not TASKS_FILE.exists():
        return []

    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid task data")

        for task in tasks:
            if not isinstance(task, dict):
                raise ValueError("Invalid task entry")
            if not {"id", "title", "due_date", "done"}.issubset(task):
                raise ValueError("Missing task fields")
            if not isinstance(task["id"], int) or task["id"] <= 0:
                raise ValueError("Invalid task ID")
            if not isinstance(task["title"], str):
                raise ValueError("Invalid title")
            if not task["title"].strip():
                raise ValueError("Empty title")
            if task["due_date"] is not None:
                if not isinstance(task["due_date"], str):
                    raise ValueError("Invalid due date")
                date.fromisoformat(task["due_date"])
            if not isinstance(task["done"], bool):
                raise ValueError("Invalid done status")

        return tasks

    except (OSError, json.JSONDecodeError, ValueError, TypeError) as error:
        print(f"Warning: Could not load tasks.json: {error}")
        print("Starting with an empty task list.")
        return []


def save_tasks(tasks):
    temp_file = TASKS_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

    temp_file.replace(TASKS_FILE)


def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    while True:
        due_date = input(
            "Enter due date (YYYY-MM-DD) or press Enter for none: "
        ).strip()

        if not due_date:
            due_date = None
            break

        try:
            due_date = date.fromisoformat(due_date).isoformat()
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "title": title,
        "due_date": due_date,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully! ID: {new_id}")


def list_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            task["due_date"] is None,
            task["due_date"] or "9999-12-31",
            task["id"]
        )
    )

    print("\n------ TO-DO LIST ------")

    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"
        due = task["due_date"] or "No due date"

        print(
            f'ID: {task["id"]} | '
            f'Title: {task["title"]} | '
            f'Due: {due} | Status: {status}'
        )

    print("-----------------------")


def mark_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            if task["done"]:
                print("Task is already completed.")
            else:
                task["done"] = True
                save_tasks(tasks)
                print("Task marked as completed!")
            return

    print(f"Error: Task ID {task_id} does not exist.")


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print(f"Error: Task ID {task_id} does not exist.")


def main():
    tasks = load_tasks()

    print("\nWelcome to To-Do Manager!")
    print("Commands: add, list, done <id>, delete <id>, quit")

    while True:
        command = input("\ntodo> ").strip().split()

        if not command:
            continue

        action = command[0].lower()

        if action == "add":
            add_task(tasks)

        elif action == "list":
            list_tasks(tasks)

        elif action in ("done", "delete"):
            if len(command) != 2:
                print(f"Usage: {action} <id>")
                continue

            try:
                task_id = int(command[1])
                if task_id <= 0:
                    raise ValueError
            except ValueError:
                print("Please enter a valid positive task ID.")
                continue

            if action == "done":
                mark_done(tasks, task_id)
            else:
                delete_task(tasks, task_id)

        elif action == "quit":
            print("Goodbye! Tasks are saved.")
            break

        else:
            print("Unknown command. Please try again.")


if __name__ == "__main__":
    main()
