"""Unit tests for TaskManager class.

Tests for all CRUD operations: create, read, update, delete, and state queries.
Task ID References: T018, T025, T030, T036, T041
"""

import unittest
from src.manager import TaskManager
from src.models import Task


class TestTaskManager(unittest.TestCase):
    """Test TaskManager business logic."""

    def setUp(self) -> None:
        """Create fresh TaskManager for each test."""
        self.manager = TaskManager()

    def test_manager_initialization(self) -> None:
        """Test TaskManager starts empty with ID counter at 1."""
        self.assertTrue(self.manager.is_empty())
        self.assertEqual(self.manager._next_id, 1)
        self.assertEqual(len(self.manager.tasks), 0)

    # Tests for create_task (T018)
    def test_create_task_basic(self) -> None:
        """Test create_task returns Task with correct fields."""
        task = self.manager.create_task("Buy groceries", "milk, eggs")
        self.assertIsInstance(task, Task)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "milk, eggs")
        self.assertFalse(task.completed)
        self.assertIsNotNone(task.created_at)

    def test_create_task_auto_increment(self) -> None:
        """Test create_task auto-increments IDs."""
        task1 = self.manager.create_task("Task 1", "")
        task2 = self.manager.create_task("Task 2", "")
        task3 = self.manager.create_task("Task 3", "")
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_create_task_empty_description(self) -> None:
        """Test create_task with empty description (optional)."""
        task = self.manager.create_task("Task", "")
        self.assertEqual(task.description, "")

    def test_create_task_stored_in_memory(self) -> None:
        """Test created task is stored in manager.tasks."""
        task = self.manager.create_task("Task", "desc")
        self.assertIn(task.id, self.manager.tasks)
        self.assertEqual(self.manager.tasks[task.id], task)

    # Tests for get_task (T036)
    def test_get_task_found(self) -> None:
        """Test get_task returns task when found."""
        created = self.manager.create_task("Task", "")
        found = self.manager.get_task(created.id)
        self.assertEqual(found, created)

    def test_get_task_not_found(self) -> None:
        """Test get_task returns None when task not found."""
        self.assertIsNone(self.manager.get_task(99))

    # Tests for get_all_tasks (T025)
    def test_get_all_tasks_empty(self) -> None:
        """Test get_all_tasks returns empty list when no tasks."""
        self.assertEqual(self.manager.get_all_tasks(), [])

    def test_get_all_tasks_returns_sorted(self) -> None:
        """Test get_all_tasks returns tasks sorted by ID."""
        task3 = self.manager.create_task("Task 3", "")
        task1 = self.manager.create_task("Task 1", "")
        task2 = self.manager.create_task("Task 2", "")
        # Created out of order, but should be retrieved in order
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(all_tasks[0].id, task3.id)
        self.assertEqual(all_tasks[1].id, task1.id)
        self.assertEqual(all_tasks[2].id, task2.id)

    # Tests for update_task (T036)
    def test_update_task_title(self) -> None:
        """Test update_task modifies title."""
        task = self.manager.create_task("Old title", "desc")
        updated = self.manager.update_task(task.id, title="New title")
        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "desc")

    def test_update_task_description(self) -> None:
        """Test update_task modifies description."""
        task = self.manager.create_task("title", "old desc")
        updated = self.manager.update_task(task.id, description="new desc")
        self.assertEqual(updated.title, "title")
        self.assertEqual(updated.description, "new desc")

    def test_update_task_both_fields(self) -> None:
        """Test update_task can modify both title and description."""
        task = self.manager.create_task("old", "old")
        updated = self.manager.update_task(
            task.id, title="new", description="new"
        )
        self.assertEqual(updated.title, "new")
        self.assertEqual(updated.description, "new")

    def test_update_task_none_values_no_change(self) -> None:
        """Test update_task with None values doesn't change fields."""
        task = self.manager.create_task("title", "desc")
        updated = self.manager.update_task(task.id, title=None, description=None)
        self.assertEqual(updated.title, "title")
        self.assertEqual(updated.description, "desc")

    def test_update_task_not_found(self) -> None:
        """Test update_task returns None when task not found."""
        result = self.manager.update_task(99, title="new")
        self.assertIsNone(result)

    # Tests for toggle_task_completion (T030)
    def test_toggle_task_not_done_to_done(self) -> None:
        """Test toggle_task flips False to True."""
        task = self.manager.create_task("Task", "")
        self.assertFalse(task.completed)
        toggled = self.manager.toggle_task_completion(task.id)
        self.assertTrue(toggled.completed)

    def test_toggle_task_done_to_not_done(self) -> None:
        """Test toggle_task flips True to False."""
        task = self.manager.create_task("Task", "")
        task.completed = True
        toggled = self.manager.toggle_task_completion(task.id)
        self.assertFalse(toggled.completed)

    def test_toggle_task_not_found(self) -> None:
        """Test toggle_task returns None when task not found."""
        result = self.manager.toggle_task_completion(99)
        self.assertIsNone(result)

    # Tests for delete_task (T041)
    def test_delete_task_success(self) -> None:
        """Test delete_task returns True on successful delete."""
        task = self.manager.create_task("Task", "")
        success = self.manager.delete_task(task.id)
        self.assertTrue(success)

    def test_delete_task_removes_from_memory(self) -> None:
        """Test delete_task removes task from memory."""
        task = self.manager.create_task("Task", "")
        self.manager.delete_task(task.id)
        self.assertIsNone(self.manager.get_task(task.id))

    def test_delete_task_not_found(self) -> None:
        """Test delete_task returns False when task not found."""
        success = self.manager.delete_task(99)
        self.assertFalse(success)

    # Tests for is_empty (T025)
    def test_is_empty_true(self) -> None:
        """Test is_empty returns True when no tasks."""
        self.assertTrue(self.manager.is_empty())

    def test_is_empty_false(self) -> None:
        """Test is_empty returns False when tasks exist."""
        self.manager.create_task("Task", "")
        self.assertFalse(self.manager.is_empty())


if __name__ == "__main__":
    unittest.main()
