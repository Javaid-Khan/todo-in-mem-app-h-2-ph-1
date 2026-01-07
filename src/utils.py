"""Utility functions for Phase I todo application.

This module provides helper functions for terminal interaction and screen management.
Reference: plan.md "Utilities" section
Task ID Reference: T012
"""

import os


def clear_screen() -> None:
    """Clear terminal screen in a cross-platform way.

    Uses 'clear' command on POSIX systems (Linux, macOS) and 'cls' on Windows.
    Useful for cleaning up the terminal before displaying menus.

    Example:
        >>> clear_screen()  # Terminal screen is now cleared
    """
    os.system("clear" if os.name == "posix" else "cls")


def prompt_for_input(message: str) -> str:
    """Get user input with a message prompt.

    Displays the message to the user and captures their input from stdin.
    Strips trailing whitespace (but preserves inner whitespace).
    Used throughout the application for menu selections and task data input.

    Args:
        message: Prompt message to display to the user

    Returns:
        User's input with trailing whitespace removed

    Example:
        >>> choice = prompt_for_input("Select an option (1-6): ")
        >>> title = prompt_for_input("Task title: ")
    """
    return input(message).rstrip()
