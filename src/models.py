"""Task data model for Phase I todo application.

This module defines the Task dataclass representing a single todo item.
Reference: plan.md "Task Model" section, spec.md "Key Entities" section
Task ID Reference: T007
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:
    """Represents a single todo item.

    Immutable fields:
        id: Unique sequential task identifier (never changes)
        created_at: Task creation timestamp (never changes)

    Mutable fields:
        title: Task summary (can be updated)
        description: Optional task details (can be updated)
        completed: Completion status (can be toggled)

    Attributes:
        id: Unique sequential task identifier (int)
        title: Task summary (str, 1-200 characters)
        description: Optional task details (str, max 1000 characters)
        completed: Completion status (bool, False="Not Done", True="Done")
        created_at: Task creation timestamp in local timezone (datetime)
    """

    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime

    def format_display(self) -> str:
        """Return formatted task for display in task list.

        Format: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS

        The status is derived from the completed boolean:
        - False displays as "Not Done"
        - True displays as "Done"

        Returns:
            Formatted task string ready for console display

        Example:
            >>> task = Task(id=1, title="Buy groceries", description="milk, eggs",
            ...             completed=False, created_at=datetime(2026, 1, 7, 14, 30, 22))
            >>> task.format_display()
            '[1] Buy groceries (Not Done) - Created: 2026-01-07 14:30:22'
        """
        status = "Done" if self.completed else "Not Done"
        created_str = self.created_at.strftime("%Y-%m-%d %H:%M:%S")
        return f"[{self.id}] {self.title} ({status}) - Created: {created_str}"
