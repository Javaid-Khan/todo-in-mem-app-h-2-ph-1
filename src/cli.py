"""CLI interface for Phase I todo application.

This module provides the command-line interface for user interaction including
menu display, input handling, and all user story operations.
Reference: plan.md "CLI Interface" section
Task ID References: T011, T015, T016, T023, T024, T028, T029, T034, T035, T039, T040
"""

from typing import Optional
from .manager import TaskManager
from .validators import ValidationError, validate_menu_choice, validate_title, \
    validate_description, validate_task_id, validate_confirmation
from .utils import prompt_for_input


class CLI:
    """Handles user interaction and menu loop.

    Provides all prompts, menus, and error messaging. Coordinates user input
    with TaskManager business logic. Implements all user story workflows
    (Create, View, Toggle, Update, Delete).

    Attributes:
        manager: TaskManager instance for this session
        MENU_PROMPT: Multi-line string with main menu options
    """

    MENU_PROMPT = """
============= TODO APPLICATION =============
1. Add Task
2. View Tasks
3. Mark Complete/Incomplete
4. Update Task
5. Delete Task
6. Exit

Select an option (1-6): """

    def __init__(self, manager: TaskManager) -> None:
        """Initialize CLI with a TaskManager instance.

        Args:
            manager: TaskManager instance for this session

        Reference: T011 - CLI class foundation
        """
        self.manager = manager

    def run(self) -> None:
        """Main application loop.

        Displays menu and processes user commands until user selects exit (option 6).
        Handles all menu selections and routes to appropriate handlers.

        Reference: T016 - CLI.run() and menu routing implementation
        """
        while True:
            self._display_menu()

    def _display_menu(self) -> None:
        """Display main menu and handle user selection.

        Prompts user for menu choice, validates it, and routes to appropriate handler.
        Catches and displays validation errors, then returns to menu.

        Reference: T016 - CLI._display_menu() implementation
        """
        choice_str = prompt_for_input(self.MENU_PROMPT)

        try:
            choice = validate_menu_choice(choice_str)
        except ValidationError as e:
            self._error(str(e))
            return

        # Route to appropriate handler (T015-T040)
        if choice == 1:
            self._add_task()  # T015
        elif choice == 2:
            self._view_tasks()  # T023
        elif choice == 3:
            self._toggle_task()  # T028
        elif choice == 4:
            self._update_task()  # T034
        elif choice == 5:
            self._delete_task()  # T039
        elif choice == 6:
            self._exit()

    # User Story 1: Create Task (T015, T016)
    def _add_task(self) -> None:
        """Prompt for new task and add to manager (US1: Create Task).

        Flow:
        1. Prompt for task title
        2. Validate title (1-200 chars, non-empty)
        3. Prompt for optional description
        4. Validate description (max 1000 chars)
        5. Call manager.create_task()
        6. Display success message

        Reference: T015 - CLI._add_task() implementation
        """
        title = prompt_for_input("Task title: ")

        try:
            validate_title(title)
        except ValidationError as e:
            self._error(str(e))
            return

        description = prompt_for_input(
            "Description (press Enter to skip): "
        )

        try:
            validate_description(description)
        except ValidationError as e:
            self._error(str(e))
            return

        task = self.manager.create_task(title, description)
        self._success(f"Task {task.id} created.")

    # User Story 2: View Tasks (T023, T024)
    def _view_tasks(self) -> None:
        """Display all tasks (US2: View Tasks).

        Shows all tasks in order by ID, or "No tasks yet." if empty.
        Uses Task.format_display() for consistent formatting.

        Reference: T023 - CLI._view_tasks() implementation
        """
        if self.manager.is_empty():
            print("No tasks yet.")
        else:
            tasks = self.manager.get_all_tasks()
            for task in tasks:
                print(task.format_display())

    # User Story 3: Mark Complete/Incomplete (T028, T029)
    def _toggle_task(self) -> None:
        """Prompt for task ID and toggle completion (US3: Mark Complete).

        Flow:
        1. Check if task list is empty; show error if so
        2. Prompt for task ID
        3. Validate task ID
        4. Call manager.toggle_task_completion()
        5. Display success or "not found" error

        Reference: T028 - CLI._toggle_task() implementation
        """
        if self.manager.is_empty():
            self._error("No tasks to modify. Create a task first.")
            return

        task_id_str = prompt_for_input("Task ID: ")

        try:
            task_id = validate_task_id(task_id_str)
        except ValidationError as e:
            self._error(str(e))
            return

        task = self.manager.toggle_task_completion(task_id)
        if not task:
            self._error(
                f"Task ID {task_id} not found. Please check the task list."
            )
            return

        status = "Done" if task.completed else "Not Done"
        self._success(f"Task {task_id} marked as {status}.")

    # User Story 4: Update Task (T034, T035)
    def _update_task(self) -> None:
        """Prompt for task ID and update title/description (US4: Update Task).

        Flow:
        1. Check if task list is empty; show error if so
        2. Prompt for task ID
        3. Validate task ID
        4. Show current title and description
        5. Prompt for new title (Enter to keep); validate if provided
        6. Prompt for new description (Enter to keep); validate if provided
        7. Call manager.update_task() with provided/None values
        8. Display success or error

        Reference: T034 - CLI._update_task() implementation
        """
        if self.manager.is_empty():
            self._error("No tasks to modify. Create a task first.")
            return

        task_id_str = prompt_for_input("Task ID: ")

        try:
            task_id = validate_task_id(task_id_str)
        except ValidationError as e:
            self._error(str(e))
            return

        task = self.manager.get_task(task_id)
        if not task:
            self._error(
                f"Task ID {task_id} not found. Please check the task list."
            )
            return

        # Display current values
        print(f"Current title: {task.title}")
        print(f"Current description: {task.description or '(none)'}")

        # Prompt for new title
        new_title = prompt_for_input(
            "New title (press Enter to keep current): "
        )
        if new_title:
            try:
                validate_title(new_title)
            except ValidationError as e:
                self._error(str(e))
                return
        else:
            new_title = None

        # Prompt for new description
        new_description = prompt_for_input(
            "New description (press Enter to keep current): "
        )
        if new_description:
            try:
                validate_description(new_description)
            except ValidationError as e:
                self._error(str(e))
                return
        else:
            new_description = None

        self.manager.update_task(task_id, new_title, new_description)
        self._success(f"Task {task_id} updated.")

    # User Story 5: Delete Task (T039, T040)
    def _delete_task(self) -> None:
        """Prompt for task ID and delete with confirmation (US5: Delete Task).

        Flow:
        1. Check if task list is empty; show error if so
        2. Prompt for task ID
        3. Validate task ID
        4. Get task and check if found
        5. Prompt for confirmation ("Are you sure? (yes/no)")
        6. Validate confirmation response
        7. If yes: delete and display success; if no: cancel and display message

        Reference: T039 - CLI._delete_task() implementation
        """
        if self.manager.is_empty():
            self._error("No tasks to modify. Create a task first.")
            return

        task_id_str = prompt_for_input("Task ID: ")

        try:
            task_id = validate_task_id(task_id_str)
        except ValidationError as e:
            self._error(str(e))
            return

        task = self.manager.get_task(task_id)
        if not task:
            self._error(
                f"Task ID {task_id} not found. Please check the task list."
            )
            return

        confirm = prompt_for_input("Are you sure? (yes/no): ")

        try:
            if validate_confirmation(confirm):
                self.manager.delete_task(task_id)
                self._success(f"Task {task_id} deleted.")
            else:
                print("Deletion cancelled.")
        except ValidationError as e:
            self._error(str(e))

    def _exit(self) -> None:
        """Exit the application gracefully."""
        print("Goodbye!")
        exit(0)

    def _success(self, message: str) -> None:
        """Print success message to user.

        Args:
            message: Success message to display
        """
        print(f"[OK] {message}")

    def _error(self, message: str) -> None:
        """Print error message to user.

        Args:
            message: Error message to display
        """
        print(f"[ERROR] {message}")
