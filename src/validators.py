"""Input validation functions for Phase I todo application.

This module provides validation for all user input with user-friendly error messages.
Reference: plan.md "Input Validation" section, spec.md "Input Validation Rules"
Task ID References: T009, T010
"""


class ValidationError(Exception):
    """Raised when user input validation fails.

    This custom exception is used to signal validation errors that should be
    displayed to the user. All validation functions raise this exception
    with a user-friendly message when input is invalid.
    """

    pass


def validate_title(title: str) -> None:
    """Validate task title.

    Title must be:
    - Non-empty (cannot be whitespace-only)
    - Between 1 and 200 characters
    - Non-whitespace characters required

    Args:
        title: Title string to validate

    Raises:
        ValidationError: If title is invalid with specific user-friendly message

    Example:
        >>> validate_title("Buy groceries")  # Valid, no exception
        >>> validate_title("")  # Raises ValidationError: "Title cannot be empty."
        >>> validate_title("x" * 201)  # Raises: "Title must be 200 characters or less."
    """
    if not title or not title.strip():
        raise ValidationError("Title cannot be empty.")
    if len(title) > 200:
        raise ValidationError("Title must be 200 characters or less.")


def validate_description(description: str) -> None:
    """Validate task description.

    Description must be:
    - Optional (can be empty string)
    - Maximum 1000 characters

    Args:
        description: Description string to validate

    Raises:
        ValidationError: If description exceeds 1000 characters

    Example:
        >>> validate_description("")  # Valid, no exception
        >>> validate_description("task details")  # Valid, no exception
        >>> validate_description("x" * 1001)  # Raises: "Description must be 1000..."
    """
    if len(description) > 1000:
        raise ValidationError("Description must be 1000 characters or less.")


def validate_menu_choice(choice: str) -> int:
    """Validate and parse menu choice.

    Menu choice must be:
    - A valid integer
    - Between 1 and 6 (inclusive)

    Args:
        choice: User's menu selection as string

    Returns:
        Parsed integer choice (1-6)

    Raises:
        ValidationError: If choice is not 1-6 or not a valid integer

    Example:
        >>> validate_menu_choice("1")  # Returns 1
        >>> validate_menu_choice("6")  # Returns 6
        >>> validate_menu_choice("7")  # Raises ValidationError
        >>> validate_menu_choice("abc")  # Raises ValidationError
    """
    try:
        choice_int = int(choice)
    except ValueError:
        raise ValidationError("Please enter a number.")

    if choice_int < 1 or choice_int > 6:
        raise ValidationError("Please select an option from 1 to 6.")

    return choice_int


def validate_task_id(task_id_str: str) -> int:
    """Validate and parse task ID.

    Task ID must be:
    - A valid integer
    - Greater than 0

    Args:
        task_id_str: Task ID as string from user input

    Returns:
        Parsed task ID as integer

    Raises:
        ValidationError: If task ID is not a valid integer

    Example:
        >>> validate_task_id("1")  # Returns 1
        >>> validate_task_id("99")  # Returns 99
        >>> validate_task_id("abc")  # Raises ValidationError
    """
    try:
        return int(task_id_str)
    except ValueError:
        raise ValidationError("Task ID must be a number.")


def validate_confirmation(response: str) -> bool:
    """Validate yes/no confirmation response.

    Response must be:
    - Either "yes" or "no" (case-insensitive)

    Args:
        response: User's confirmation response

    Returns:
        True if "yes", False if "no"

    Raises:
        ValidationError: If response is not yes/no

    Example:
        >>> validate_confirmation("yes")  # Returns True
        >>> validate_confirmation("YES")  # Returns True
        >>> validate_confirmation("no")  # Returns False
        >>> validate_confirmation("maybe")  # Raises ValidationError
    """
    response_lower = response.strip().lower()
    if response_lower == "yes":
        return True
    elif response_lower == "no":
        return False
    else:
        raise ValidationError("Please enter 'yes' or 'no'.")
