"""Application entry point for Phase I todo application.

This module serves as the entry point when running: python -m src
It initializes the TaskManager and CLI, then starts the main application loop.

Reference: plan.md "Application Entry Point" section
Task ID Reference: T013
"""

from .manager import TaskManager
from .cli import CLI


def main() -> None:
    """Application entry point.

    Initializes TaskManager and CLI, then runs the main loop.
    TaskManager is created fresh each time (in-memory only, Phase I behavior).
    CLI runs until user selects exit option.

    Reference: T013 - Application entry point implementation
    """
    manager = TaskManager()
    cli = CLI(manager)
    cli.run()


if __name__ == "__main__":
    main()
