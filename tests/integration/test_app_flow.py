"""Integration tests for end-to-end application workflows.

Tests full user story workflows: create, view, mark complete, update, delete.
Task ID References: T020, T026, T031, T037, T042, T047
"""

import unittest
from src.manager import TaskManager


class TestAppFlow(unittest.TestCase):
    """Test complete application workflows."""

    def setUp(self) -> None:
        """Create fresh manager for each test."""
        self.manager = TaskManager()

    # User Story 1: Create Task (T020)
    def test_create_and_view_task(self) -> None:
        """Test can create task and view it in list."""
        # Create task
        task = self.manager.create_task("Buy groceries", "milk, eggs")
        self.assertEqual(task.id, 1)

        # View tasks
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[0].title, "Buy groceries")

    def test_create_multiple_tasks_view_order(self) -> None:
        """Test multiple tasks display in creation order."""
        task1 = self.manager.create_task("Task 1", "")
        task2 = self.manager.create_task("Task 2", "")
        task3 = self.manager.create_task("Task 3", "")

        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)
        self.assertEqual(all_tasks[0].id, task1.id)
        self.assertEqual(all_tasks[1].id, task2.id)
        self.assertEqual(all_tasks[2].id, task3.id)

    def test_task_format_display_in_list(self) -> None:
        """Test tasks display in correct format."""
        self.manager.create_task("Buy groceries", "milk, eggs")
        all_tasks = self.manager.get_all_tasks()
        display = all_tasks[0].format_display()
        # Should match: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
        self.assertIn("[1]", display)
        self.assertIn("Buy groceries", display)
        self.assertIn("(Not Done)", display)
        self.assertIn("Created:", display)

    # User Story 2: View Tasks (T026)
    def test_view_empty_task_list(self) -> None:
        """Test view empty list."""
        self.assertTrue(self.manager.is_empty())
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)

    # User Story 3: Mark Complete (T031)
    def test_mark_task_complete_then_not_done(self) -> None:
        """Test toggle task status Done and back to Not Done."""
        task = self.manager.create_task("Task", "")
        self.assertFalse(task.completed)

        # Mark complete
        toggled = self.manager.toggle_task_completion(task.id)
        self.assertTrue(toggled.completed)

        # Mark not done
        toggled = self.manager.toggle_task_completion(task.id)
        self.assertFalse(toggled.completed)

    def test_complete_status_persists_in_list(self) -> None:
        """Test completed status shows in task list."""
        task = self.manager.create_task("Task", "")
        self.manager.toggle_task_completion(task.id)

        all_tasks = self.manager.get_all_tasks()
        display = all_tasks[0].format_display()
        self.assertIn("(Done)", display)

    # User Story 4: Update Task (T037)
    def test_update_task_title_only(self) -> None:
        """Test update task title while keeping description."""
        task = self.manager.create_task("Old title", "original desc")
        self.manager.update_task(task.id, title="New title")

        updated = self.manager.get_task(task.id)
        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "original desc")

    def test_update_task_description_only(self) -> None:
        """Test update task description while keeping title."""
        task = self.manager.create_task("original", "old desc")
        self.manager.update_task(task.id, description="new desc")

        updated = self.manager.get_task(task.id)
        self.assertEqual(updated.title, "original")
        self.assertEqual(updated.description, "new desc")

    def test_update_both_title_and_description(self) -> None:
        """Test update both fields simultaneously."""
        task = self.manager.create_task("old title", "old desc")
        self.manager.update_task(task.id, title="new title", description="new desc")

        updated = self.manager.get_task(task.id)
        self.assertEqual(updated.title, "new title")
        self.assertEqual(updated.description, "new desc")

    def test_update_preserves_completion_status(self) -> None:
        """Test update doesn't change completion status."""
        task = self.manager.create_task("Task", "desc")
        self.manager.toggle_task_completion(task.id)
        self.manager.update_task(task.id, title="new title")

        updated = self.manager.get_task(task.id)
        self.assertTrue(updated.completed)

    # User Story 5: Delete Task (T042)
    def test_delete_task_removes_from_list(self) -> None:
        """Test delete task removes it from view."""
        task = self.manager.create_task("Task to delete", "")
        self.manager.delete_task(task.id)

        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)

    def test_delete_task_with_multiple_tasks(self) -> None:
        """Test delete one task leaves others."""
        task1 = self.manager.create_task("Task 1", "")
        task2 = self.manager.create_task("Task 2", "")
        task3 = self.manager.create_task("Task 3", "")

        self.manager.delete_task(task2.id)

        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 2)
        self.assertEqual(all_tasks[0].id, task1.id)
        self.assertEqual(all_tasks[1].id, task3.id)

    # Full workflow tests (T047)
    def test_full_workflow_create_view_toggle_update_delete(self) -> None:
        """Test complete workflow: create, view, toggle, update, delete."""
        # 1. Create task
        task = self.manager.create_task("Buy milk", "at grocery store")
        self.assertEqual(task.id, 1)

        # 2. View task
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 1)

        # 3. Mark complete
        self.manager.toggle_task_completion(task.id)
        all_tasks = self.manager.get_all_tasks()
        self.assertTrue(all_tasks[0].completed)

        # 4. Update task
        self.manager.update_task(task.id, title="Buy milk and cheese")
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(all_tasks[0].title, "Buy milk and cheese")

        # 5. Delete task
        self.manager.delete_task(task.id)
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)

    def test_multiple_tasks_full_workflow(self) -> None:
        """Test workflow with multiple tasks."""
        # Create 3 tasks
        task1 = self.manager.create_task("Task 1", "desc 1")
        task2 = self.manager.create_task("Task 2", "desc 2")
        task3 = self.manager.create_task("Task 3", "desc 3")

        # Mark task 2 complete
        self.manager.toggle_task_completion(task2.id)

        # Update task 1
        self.manager.update_task(task1.id, title="Updated Task 1")

        # Delete task 3
        self.manager.delete_task(task3.id)

        # Verify final state
        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 2)
        self.assertEqual(all_tasks[0].title, "Updated Task 1")
        self.assertFalse(all_tasks[0].completed)
        self.assertEqual(all_tasks[1].title, "Task 2")
        self.assertTrue(all_tasks[1].completed)


if __name__ == "__main__":
    unittest.main()
