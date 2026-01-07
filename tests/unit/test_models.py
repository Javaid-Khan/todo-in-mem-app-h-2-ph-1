"""Unit tests for Task model.

Tests for Task dataclass creation, field validation, and display formatting.
Task ID References: T017 - Task model tests
"""

import unittest
from datetime import datetime
from src.models import Task


class TestTaskModel(unittest.TestCase):
    """Test Task dataclass and its methods."""

    def setUp(self) -> None:
        """Create sample task for testing."""
        self.created_at = datetime(2026, 1, 7, 14, 30, 22)
        self.task = Task(
            id=1,
            title="Buy groceries",
            description="milk, eggs, bread",
            completed=False,
            created_at=self.created_at,
        )

    def test_task_creation(self) -> None:
        """Test Task dataclass creation with all fields."""
        self.assertEqual(self.task.id, 1)
        self.assertEqual(self.task.title, "Buy groceries")
        self.assertEqual(self.task.description, "milk, eggs, bread")
        self.assertFalse(self.task.completed)
        self.assertEqual(self.task.created_at, self.created_at)

    def test_format_display_not_done(self) -> None:
        """Test format_display() for Not Done task."""
        expected = "[1] Buy groceries (Not Done) - Created: 2026-01-07 14:30:22"
        self.assertEqual(self.task.format_display(), expected)

    def test_format_display_done(self) -> None:
        """Test format_display() for Done task."""
        self.task.completed = True
        expected = "[1] Buy groceries (Done) - Created: 2026-01-07 14:30:22"
        self.assertEqual(self.task.format_display(), expected)

    def test_format_display_empty_description(self) -> None:
        """Test format_display() with empty description."""
        task = Task(
            id=2,
            title="Task without description",
            description="",
            completed=False,
            created_at=self.created_at,
        )
        expected = "[2] Task without description (Not Done) - Created: 2026-01-07 14:30:22"
        self.assertEqual(task.format_display(), expected)

    def test_task_equality(self) -> None:
        """Test Task equality when all fields match."""
        task2 = Task(
            id=1,
            title="Buy groceries",
            description="milk, eggs, bread",
            completed=False,
            created_at=self.created_at,
        )
        self.assertEqual(self.task, task2)

    def test_task_inequality(self) -> None:
        """Test Task inequality when fields differ."""
        task2 = Task(
            id=2,  # Different ID
            title="Buy groceries",
            description="milk, eggs, bread",
            completed=False,
            created_at=self.created_at,
        )
        self.assertNotEqual(self.task, task2)


if __name__ == "__main__":
    unittest.main()
