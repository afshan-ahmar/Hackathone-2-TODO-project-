"""Service layer for the Todo application."""
from typing import Dict, List, Optional
from .models import Task, TaskStatus
import uuid
from datetime import datetime


class TodoService:
    """Service class for managing todo tasks."""

    def __init__(self):
        """Initialize the todo service with an empty in-memory storage."""
        self._tasks: Dict[str, Task] = {}

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to the service.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            The created Task object
        """
        # Generate a short UUID (first 8 characters)
        task_id = str(uuid.uuid4())[:8]

        # Create a new task
        task = Task(
            id=task_id,
            title=title,
            description=description,
            status=TaskStatus.PENDING,
            created_at=datetime.now()
        )

        # Store the task
        self._tasks[task_id] = task

        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks.

        Returns:
            A list of all Task objects
        """
        return list(self._tasks.values())

    def update_task(self, task_id: str, title: Optional[str] = None,
                   description: Optional[str] = None) -> bool:
        """Update a task's title or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was updated, False if the task was not found
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]

        # Update fields if provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return True

    def delete_task(self, task_id: str) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if the task was not found
        """
        if task_id not in self._tasks:
            return False

        del self._tasks[task_id]
        return True

    def toggle_task_status(self, task_id: str) -> bool:
        """Toggle a task's status between pending and completed.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if the task was not found
        """
        if task_id not in self._tasks:
            return False

        task = self._tasks[task_id]

        # Toggle between pending and completed
        if task.status == TaskStatus.PENDING:
            task.status = TaskStatus.COMPLETED
        else:
            task.status = TaskStatus.PENDING

        return True