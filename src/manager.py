"""TaskManager class for in-memory task storage and operations.

This module provides the business logic for task management including CRUD operations
on tasks stored in-memory using a dictionary.
Reference: plan.md "Task Manager" section
Task ID References: T008, T014, T021, T027, T032, T038
"""

from typing import Optional, List
from datetime import datetime
from .models import Task


class TaskManager:
    """Manages in-memory task storage and operations.

    Stores tasks in a dictionary keyed by task ID. Automatically increments IDs
    for new tasks. Provides CRUD operations (create, read, update, delete) and
    query methods. All data is lost when the application exits (Phase I behavior).

    Attributes:
        tasks: Dict mapping task ID (int) to Task objects
        _next_id: Counter for auto-incrementing task IDs
    """

    def __init__(self) -> None:
        """Initialize empty task store and ID counter.

        Creates an empty tasks dictionary and sets the next ID to 1.
        Ready to accept create_task() calls.
        """
        self.tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: str = "") -> Task:
        """Create and store a new task.

        Validates that title and description are provided before calling this method.
        Assigns auto-incremented ID, sets completion to False, and captures current
        timestamp. Task is immediately stored in memory.

        Args:
            title: Task title (validated before call, 1-200 characters)
            description: Optional task description (validated before call, max 1000 chars)

        Returns:
            Created Task object with auto-assigned ID and current timestamp

        Reference: T014 - TaskManager.create_task implementation
        """
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            completed=False,
            created_at=datetime.now(),
        )
        self.tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by ID.

        Returns the task if found, None otherwise.

        Args:
            task_id: Task ID to retrieve

        Returns:
            Task object if found, None if not found

        Reference: T032 - TaskManager.get_task implementation
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks in ID order.

        Returns a list of all Task objects sorted by task ID ascending.
        Useful for displaying the complete task list to users.

        Returns:
            List of Task objects sorted by ID, or empty list if no tasks

        Reference: T021 - TaskManager.get_all_tasks implementation
        """
        return sorted(self.tasks.values(), key=lambda t: t.id)

    def update_task(
        self, task_id: int, title: Optional[str] = None, description: Optional[str] = None
    ) -> Optional[Task]:
        """Update a task's title and/or description.

        Allows selective updates: if title is None, title is not changed.
        If description is None, description is not changed. If neither is provided,
        the task is returned unchanged. Task ID and created_at are never modified.

        Args:
            task_id: Task ID to update
            title: New title if provided (validated before call), None to keep current
            description: New description if provided (validated before call), None to keep

        Returns:
            Updated Task object if found, None if not found

        Reference: T033 - TaskManager.update_task implementation
        """
        task = self.tasks.get(task_id)
        if not task:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def toggle_task_completion(self, task_id: int) -> Optional[Task]:
        """Toggle a task's completion status.

        Flips the completed boolean: False becomes True, True becomes False.
        This is the primary way users indicate task progress.

        Args:
            task_id: Task ID to toggle

        Returns:
            Updated Task object if found, None if not found

        Reference: T027 - TaskManager.toggle_task_completion implementation
        """
        task = self.tasks.get(task_id)
        if not task:
            return None

        task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Removes the task from in-memory storage permanently (for this session).
        Returns success/failure status. Note that task IDs are never reused even
        after deletion.

        Args:
            task_id: Task ID to delete

        Returns:
            True if task was deleted, False if task not found

        Reference: T038 - TaskManager.delete_task implementation
        """
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def is_empty(self) -> bool:
        """Check if task list is empty.

        Useful for determining whether to show "No tasks yet" message or
        allowing modification operations.

        Returns:
            True if no tasks in memory, False if tasks exist

        Reference: T022 - TaskManager.is_empty implementation
        """
        return len(self.tasks) == 0
