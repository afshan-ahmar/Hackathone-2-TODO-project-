"""Data models for the Todo application."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """Status of a task."""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a todo task."""
    id: str
    title: str
    description: Optional[str]
    status: TaskStatus
    created_at: datetime

    def __str__(self) -> str:
        """String representation of a task."""
        status_symbol = "X" if self.status == TaskStatus.COMPLETED else "O"
        return f"[{status_symbol}] {self.id}: {self.title}"