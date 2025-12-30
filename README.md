# Evolution of Todo - Phase I

This is Phase I of the "Evolution of Todo" project - a progressive demonstration of AI-native, spec-driven software development. It starts as a simple in-memory console todo application in Phase I and will evolve through 5 phases into a fully-featured, cloud-native, event-driven AI chatbot system.

## Phase I: In-Memory Console Todo App

A simple console-based todo application with the following features:
- Add tasks with title and optional description
- View/list all tasks with ID, title, description, status, and creation date
- Update task title or description by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete (toggle status)

## Installation

1. Clone the repository
2. Install dependencies with UV:
   ```bash
   uv sync
   ```
   or with pip:
   ```bash
   pip install -e .
   ```

## Usage

Run the application:
```bash
python -m todo.main
```

Or if installed as a package:
```bash
todo-app
```

## Commands

- `add "task title" "optional description"` - Add a new task
- `list` - List all tasks
- `update <id> "new title" "optional new description"` - Update a task
- `delete <id>` - Delete a task
- `toggle <id>` - Toggle task status (complete/incomplete)
- `help` - Show help information
- `exit` - Exit the application