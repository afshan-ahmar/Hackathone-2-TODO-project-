"""Command line interface for the Todo application."""
import sys
from typing import List, Optional
from .service import TodoService
from .models import Task, TaskStatus


class TodoCLI:
    """Command line interface for the todo application."""

    def __init__(self):
        """Initialize the CLI with a todo service."""
        self.service = TodoService()

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the Todo App!")
        print("Type 'help' for available commands or 'exit' to quit.")
        print()

        while True:
            try:
                # Get user input
                user_input = input("> ").strip()

                if not user_input:
                    continue

                # Parse the command
                parts = user_input.split()
                command = parts[0].lower()

                # Handle different commands
                if command == "exit":
                    print("Goodbye!")
                    break
                elif command == "help":
                    self._handle_help()
                elif command == "add":
                    self._handle_add(parts)
                elif command == "list":
                    self._handle_list(parts)
                elif command == "update":
                    self._handle_update(parts)
                elif command == "delete":
                    self._handle_delete(parts)
                elif command == "toggle":
                    self._handle_toggle(parts)
                else:
                    print(f"Unknown command: {command}. Type 'help' for available commands.")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

    def _handle_help(self):
        """Display help information."""
        help_text = """
Available commands:
  add "title" ["description"]     - Add a new task
  list                           - List all tasks
  update id "title" ["description"] - Update a task
  delete id                      - Delete a task
  toggle id                      - Toggle task status
  help                           - Show this help message
  exit                           - Exit the application

Examples:
  add "Buy groceries" "Milk, bread, eggs"
  list
  update abc1234 "Buy groceries" "Milk, bread, eggs, fruits"
  delete abc1234
  toggle abc1234
"""
        print(help_text)

    def _handle_add(self, parts: List[str]):
        """Handle the add command."""
        if len(parts) < 2:
            print("Usage: add \"title\" [\"description\"]")
            return

        # Join the title parts (in case title has spaces)
        title_parts = []
        desc_parts = []
        in_title = False
        in_desc = False
        current_part = ""

        i = 1  # Start from the first argument after 'add'
        while i < len(parts):
            part = parts[i]

            # Check if part starts with quote
            if part.startswith('"'):
                if part.endswith('"') and len(part) > 1:
                    # Single part with both quotes
                    if not in_title:
                        title_parts.append(part[1:-1])
                    elif not in_desc:
                        desc_parts.append(part[1:-1])
                else:
                    # Start of quoted section
                    current_part = part[1:]  # Remove opening quote
                    if not in_title:
                        in_title = True
                    elif not in_desc:
                        in_desc = True
            elif part.endswith('"') and in_title:
                # End of title quote
                current_part += " " + part[:-1]  # Add part without closing quote
                title_parts.append(current_part)
                current_part = ""
                in_title = False
            elif part.endswith('"') and in_desc:
                # End of description quote
                current_part += " " + part[:-1]  # Add part without closing quote
                desc_parts.append(current_part)
                current_part = ""
                in_desc = False
            elif in_title or in_desc:
                # Middle of quoted section
                current_part += " " + part
            else:
                # Regular part
                title_parts.append(part)

            i += 1

        title = " ".join(title_parts)
        description = " ".join(desc_parts) if desc_parts else None

        if not title:
            print("Title is required for add command")
            return

        task = self.service.add_task(title, description)
        print(f"Added task: {task.id} - {task.title}")
        if description:
            print(f"Description: {description}")

    def _handle_list(self, parts: List[str]):
        """Handle the list command."""
        if len(parts) > 1:
            print("Usage: list")
            return

        tasks = self.service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"Found {len(tasks)} task(s):")
        print("-" * 60)
        for task in tasks:
            status_symbol = "✓" if task.status == TaskStatus.COMPLETED else "○"
            status_text = "COMPLETED" if task.status == TaskStatus.COMPLETED else "PENDING"
            print(f"{status_symbol} [{task.id}] {task.title}")
            if task.description:
                print(f"    Description: {task.description}")
            print(f"    Status: {status_text} | Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print()

    def _handle_update(self, parts: List[str]):
        """Handle the update command."""
        if len(parts) < 3:
            print("Usage: update id \"title\" [\"description\"]")
            return

        task_id = parts[1]

        # Find the task first
        task = self.service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        # Process the title and description
        title_parts = []
        desc_parts = []
        in_title = False
        in_desc = False
        current_part = ""

        i = 2  # Start from the third argument (after 'update' and 'id')
        while i < len(parts):
            part = parts[i]

            # Check if part starts with quote
            if part.startswith('"'):
                if part.endswith('"') and len(part) > 1:
                    # Single part with both quotes
                    if not in_title:
                        title_parts.append(part[1:-1])
                    elif not in_desc:
                        desc_parts.append(part[1:-1])
                else:
                    # Start of quoted section
                    current_part = part[1:]  # Remove opening quote
                    if not in_title:
                        in_title = True
                    elif not in_desc:
                        in_desc = True
            elif part.endswith('"') and in_title:
                # End of title quote
                current_part += " " + part[:-1]  # Add part without closing quote
                title_parts.append(current_part)
                current_part = ""
                in_title = False
            elif part.endswith('"') and in_desc:
                # End of description quote
                current_part += " " + part[:-1]  # Add part without closing quote
                desc_parts.append(current_part)
                current_part = ""
                in_desc = False
            elif in_title or in_desc:
                # Middle of quoted section
                current_part += " " + part
            else:
                # Regular part
                title_parts.append(part)

            i += 1

        title = " ".join(title_parts) if title_parts else None
        description = " ".join(desc_parts) if desc_parts else None

        # Update the task
        success = self.service.update_task(task_id, title, description)

        if success:
            print(f"Updated task: {task_id}")
            updated_task = self.service.get_task(task_id)
            if updated_task:
                print(f"New title: {updated_task.title}")
                if updated_task.description:
                    print(f"New description: {updated_task.description}")
        else:
            print(f"Failed to update task with ID {task_id}.")

    def _handle_delete(self, parts: List[str]):
        """Handle the delete command."""
        if len(parts) != 2:
            print("Usage: delete id")
            return

        task_id = parts[1]

        # Find the task first
        task = self.service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        success = self.service.delete_task(task_id)

        if success:
            print(f"Deleted task: {task_id} - {task.title}")
        else:
            print(f"Failed to delete task with ID {task_id}.")

    def _handle_toggle(self, parts: List[str]):
        """Handle the toggle command."""
        if len(parts) != 2:
            print("Usage: toggle id")
            return

        task_id = parts[1]

        # Find the task first
        task = self.service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found.")
            return

        success = self.service.toggle_task_status(task_id)

        if success:
            updated_task = self.service.get_task(task_id)
            if updated_task:
                status = "completed" if updated_task.status == TaskStatus.COMPLETED else "pending"
                print(f"Toggled task: {task_id} - now {status}")
        else:
            print(f"Failed to toggle task with ID {task_id}.")