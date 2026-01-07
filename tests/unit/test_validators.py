"""Unit tests for input validation functions.

Tests for all validators: title, description, menu choice, task ID, confirmation.
Task ID Reference: T019
"""

import unittest
from src.validators import (
    ValidationError,
    validate_title,
    validate_description,
    validate_menu_choice,
    validate_task_id,
    validate_confirmation,
)


class TestValidators(unittest.TestCase):
    """Test all validation functions."""

    # Tests for validate_title
    def test_validate_title_valid(self) -> None:
        """Test validate_title accepts valid titles."""
        validate_title("Buy groceries")  # Should not raise
        validate_title("A")  # Single char
        validate_title("x" * 200)  # Exactly 200 chars

    def test_validate_title_empty(self) -> None:
        """Test validate_title rejects empty string."""
        with self.assertRaises(ValidationError) as ctx:
            validate_title("")
        self.assertEqual(str(ctx.exception), "Title cannot be empty.")

    def test_validate_title_whitespace_only(self) -> None:
        """Test validate_title rejects whitespace-only."""
        with self.assertRaises(ValidationError) as ctx:
            validate_title("   ")
        self.assertEqual(str(ctx.exception), "Title cannot be empty.")

    def test_validate_title_too_long(self) -> None:
        """Test validate_title rejects > 200 chars."""
        with self.assertRaises(ValidationError) as ctx:
            validate_title("x" * 201)
        self.assertIn("200 characters", str(ctx.exception))

    # Tests for validate_description
    def test_validate_description_valid(self) -> None:
        """Test validate_description accepts valid descriptions."""
        validate_description("")  # Empty is OK
        validate_description("task details")
        validate_description("x" * 1000)  # Exactly 1000 chars

    def test_validate_description_too_long(self) -> None:
        """Test validate_description rejects > 1000 chars."""
        with self.assertRaises(ValidationError) as ctx:
            validate_description("x" * 1001)
        self.assertIn("1000 characters", str(ctx.exception))

    # Tests for validate_menu_choice
    def test_validate_menu_choice_valid(self) -> None:
        """Test validate_menu_choice accepts 1-6."""
        for choice in range(1, 7):
            result = validate_menu_choice(str(choice))
            self.assertEqual(result, choice)

    def test_validate_menu_choice_not_integer(self) -> None:
        """Test validate_menu_choice rejects non-integer."""
        with self.assertRaises(ValidationError) as ctx:
            validate_menu_choice("abc")
        self.assertIn("number", str(ctx.exception).lower())

    def test_validate_menu_choice_out_of_range(self) -> None:
        """Test validate_menu_choice rejects 0 or > 6."""
        with self.assertRaises(ValidationError) as ctx:
            validate_menu_choice("0")
        self.assertIn("1 to 6", str(ctx.exception))

        with self.assertRaises(ValidationError) as ctx:
            validate_menu_choice("7")
        self.assertIn("1 to 6", str(ctx.exception))

    # Tests for validate_task_id
    def test_validate_task_id_valid(self) -> None:
        """Test validate_task_id accepts valid integers."""
        self.assertEqual(validate_task_id("1"), 1)
        self.assertEqual(validate_task_id("99"), 99)

    def test_validate_task_id_invalid(self) -> None:
        """Test validate_task_id rejects non-integer."""
        with self.assertRaises(ValidationError) as ctx:
            validate_task_id("abc")
        self.assertIn("number", str(ctx.exception).lower())

    # Tests for validate_confirmation
    def test_validate_confirmation_yes(self) -> None:
        """Test validate_confirmation returns True for yes."""
        self.assertTrue(validate_confirmation("yes"))
        self.assertTrue(validate_confirmation("YES"))
        self.assertTrue(validate_confirmation("Yes"))

    def test_validate_confirmation_no(self) -> None:
        """Test validate_confirmation returns False for no."""
        self.assertFalse(validate_confirmation("no"))
        self.assertFalse(validate_confirmation("NO"))
        self.assertFalse(validate_confirmation("No"))

    def test_validate_confirmation_invalid(self) -> None:
        """Test validate_confirmation rejects other values."""
        with self.assertRaises(ValidationError) as ctx:
            validate_confirmation("maybe")
        self.assertIn("yes", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
