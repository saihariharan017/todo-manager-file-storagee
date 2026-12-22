
# To-Do Manager with File Storage

## Project Description
A Python-based command-line To-Do Manager application that stores tasks permanently using a JSON file.

Tasks remain saved even after closing and reopening the program.

## Features
- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Optional due dates
- Date validation (YYYY-MM-DD)
- JSON file-based storage
- Automatic task loading and saving
- Warning when the JSON file is damaged
- Pending tasks displayed first
- Tasks sorted by due date

## Technologies Used
- Python
- JSON
- VS Code

## Project Structure

```text
todo-manager-file-storage/
│
├── app.py
├── tasks.json
├── README.md
└── .gitignore
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run:

```bash
python app.py
```

## Available Commands

| Command | Description |
|---------|-------------|
| add | Add a new task |
| list | Display all tasks |
| done <id> | Mark a task as completed |
| delete <id> | Delete a task |
| quit | Exit the application |

## Adding a Task

Type `add` and enter the task title.

Enter a due date in YYYY-MM-DD format or press Enter to skip it.

## Listing Tasks

Type `list` to display all tasks.

Pending tasks appear first, sorted by due date.

## Completing a Task

Use:

```text
done 1
```

This marks task ID 1 as completed.

## Deleting a Task

Use:

```text
delete 1
```

This deletes task ID 1.

If the ID does not exist, an error message is displayed.

## Data Storage

All tasks are stored in `tasks.json`.

The application automatically loads tasks when it starts and saves changes after every modification.

If the JSON file is missing, the application starts with an empty task list. If the file is damaged, a warning is displayed instead of crashing.

## Author
Sai Hariharan
