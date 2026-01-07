# Phase I Quickstart Guide

## Overview

This guide walks through the Phase I Todo application structure and how to run, test, and extend it.

## Environment Setup

### Requirements

- **Python**: 3.13 or later
- **Package Manager**: UV (uv)
- **Standard Library Only**: No external dependencies

### Installation

```bash
# Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Navigate to project root
cd path/to/todo-in-mem-app-h-2-ph-1

# Verify Python version
python --version
# Expected: Python 3.13.x or later
```

## Project Structure

```
src/
├── __main__.py          # Application entry point
├── models.py            # Task dataclass
├── manager.py           # TaskManager business logic
├── cli.py               # CLI interface and menu loop
├── validators.py        # Input validation functions
└── utils.py             # Utility functions (prompts, display)

tests/
├── unit/
│   ├── test_models.py           # Task model tests
│   ├── test_manager.py          # TaskManager tests
│   ├── test_validators.py       # Validator function tests
│   └── test_cli.py              # CLI function tests
├── integration/
│   └── test_app_flow.py         # End-to-end user workflow tests
└── __init__.py          # Test package marker

specs/001-phase-1-basic-todo/
├── spec.md              # Feature specification
├── plan.md              # Implementation plan (this architecture)
├── data-model.md        # Task entity documentation
├── contracts/
│   └── task-model.md    # Task entity contract
└── quickstart.md        # This file
```

## Running the Application

### Run from Command Line

```bash
# From project root
python -m src

# Expected output:
# ╔════════════════════════════════════╗
# ║       TODO APPLICATION - MENU      ║
# ╚════════════════════════════════════╝
# 1. Add Task
# 2. View Tasks
# 3. Mark Complete/Incomplete
# 4. Update Task
# 5. Delete Task
# 6. Exit
#
# Select an option (1-6):
```

### Interactive Usage

Once running, the application displays a menu. Enter 1-6 to select actions:

#### 1. Add Task

```
Select an option (1-6): 1
Task title: Buy groceries
Description (press Enter to skip): milk, eggs, bread
✓ Task 1 created.

╔════════════════════════════════════╗
║       TODO APPLICATION - MENU      ║
...
```

#### 2. View Tasks

```
Select an option (1-6): 2
[1] Buy groceries (Not Done) - Created: 2026-01-07 14:30:22
[2] Write report (Done) - Created: 2026-01-07 15:45:10

╔════════════════════════════════════╗
...
```

#### 3. Mark Complete/Incomplete

```
Select an option (1-6): 3
Task ID: 1
✓ Task 1 marked as Done.

╔════════════════════════════════════╗
...
```

#### 4. Update Task

```
Select an option (1-6): 4
Task ID: 1
Current title: Buy groceries
Current description: milk, eggs, bread
New title (press Enter to keep current): Buy groceries at Whole Foods
New description (press Enter to keep current):
✓ Task 1 updated.

╔════════════════════════════════════╗
...
```

#### 5. Delete Task

```
Select an option (1-6): 5
Task ID: 1
Are you sure? (yes/no): yes
✓ Task 1 deleted.

╔════════════════════════════════════╗
...
```

#### 6. Exit

```
Select an option (1-6): 6
Goodbye!
```

## Running Tests

### Run All Tests

```bash
# From project root
python -m unittest discover -s tests -p "test_*.py" -v
```

### Run Specific Test Module

```bash
# Unit tests
python -m unittest tests.unit.test_models -v
python -m unittest tests.unit.test_manager -v
python -m unittest tests.unit.test_validators -v
python -m unittest tests.unit.test_cli -v

# Integration tests
python -m unittest tests.integration.test_app_flow -v
```

### Run with Coverage (if coverage.py installed)

```bash
# Note: coverage.py is NOT included in Phase I (stdlib only)
# For Phase I, run tests without coverage tool
python -m unittest discover -s tests -p "test_*.py" -v
```

## Code Structure

### models.py

**Defines**: Task dataclass
- `id`: Unique task identifier (int)
- `title`: Task summary (str, 1-200 chars)
- `description`: Optional details (str, max 1000 chars)
- `completed`: Status (bool)
- `created_at`: Creation timestamp (datetime)

**Methods**:
- `format_display()`: Returns formatted string for display

### manager.py

**Defines**: TaskManager class
- Manages in-memory task storage (dict)
- Provides CRUD operations
- Auto-increments task IDs

**Key Methods**:
- `create_task(title, description)` → Task
- `get_task(task_id)` → Optional[Task]
- `get_all_tasks()` → List[Task]
- `update_task(task_id, title, description)` → Optional[Task]
- `toggle_task_completion(task_id)` → Optional[Task]
- `delete_task(task_id)` → bool
- `is_empty()` → bool

### validators.py

**Defines**: Validation functions
- `validate_title(title)` → None (raises ValidationError if invalid)
- `validate_description(description)` → None
- `validate_menu_choice(choice)` → int
- `validate_task_id(task_id_str)` → int
- `validate_confirmation(response)` → bool

**Custom Exception**:
- `ValidationError(Exception)`: Raised when input validation fails

### cli.py

**Defines**: CLI class
- Manages menu loop and user interaction
- Coordinates with TaskManager for business logic

**Key Methods**:
- `run()`: Main application loop
- `_display_menu()`: Shows menu and handles selection
- `_add_task()`: Menu option 1
- `_view_tasks()`: Menu option 2
- `_toggle_task()`: Menu option 3
- `_update_task()`: Menu option 4
- `_delete_task()`: Menu option 5
- `_exit()`: Menu option 6

### utils.py

**Defines**: Utility functions
- `clear_screen()`: Clear terminal (cross-platform)
- `prompt_for_input(message)` → str: Get user input

### __main__.py

**Entry Point**:
```python
def main() -> None:
    manager = TaskManager()
    cli = CLI(manager)
    cli.run()
```

## Type System

All functions include **complete type hints** per Constitution Principle VI.

**Examples**:

```python
# models.py
@dataclass
class Task:
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime

    def format_display(self) -> str:
        ...

# manager.py
def create_task(self, title: str, description: str = "") -> Task:
    ...

def get_task(self, task_id: int) -> Optional[Task]:
    ...

# validators.py
def validate_title(title: str) -> None:
    ...

def validate_menu_choice(choice: str) -> int:
    ...

# cli.py
def __init__(self, manager: TaskManager) -> None:
    ...

def run(self) -> None:
    ...
```

## Error Handling

### Validation Errors

Invalid input is caught at the CLI layer and displays error messages:

```
✗ Error: Title must be 200 characters or less.
✗ Error: Task ID 99 not found. Please check the task list.
✗ Error: Please enter a number.
```

### Edge Cases

**Empty task list**:
```
Select an option (1-6): 2
No tasks yet.
```

**No tasks to modify**:
```
Select an option (1-6): 3
✗ Error: No tasks to modify. Create a task first.
```

**Invalid menu option**:
```
Select an option (1-6): 7
✗ Error: Please select an option from 1 to 6.
```

## Testing Examples

### Unit Test Example (test_manager.py)

```python
import unittest
from manager import TaskManager

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()

    def test_create_task(self):
        task = self.manager.create_task("Buy groceries", "milk, eggs")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy groceries")
        self.assertFalse(task.completed)

    def test_auto_increment_id(self):
        task1 = self.manager.create_task("Task 1", "")
        task2 = self.manager.create_task("Task 2", "")
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)

    def test_toggle_completion(self):
        task = self.manager.create_task("Task", "")
        self.assertFalse(task.completed)

        toggled = self.manager.toggle_task_completion(task.id)
        self.assertTrue(toggled.completed)

        toggled = self.manager.toggle_task_completion(task.id)
        self.assertFalse(toggled.completed)
```

### Integration Test Example (test_app_flow.py)

```python
import unittest
from manager import TaskManager
from cli import CLI

class TestAppFlow(unittest.TestCase):
    def setUp(self):
        self.manager = TaskManager()
        self.cli = CLI(self.manager)

    def test_create_and_view_tasks(self):
        """User can create a task and view it in the list."""
        task = self.manager.create_task("Buy groceries", "")

        all_tasks = self.manager.get_all_tasks()
        self.assertEqual(len(all_tasks), 1)
        self.assertEqual(all_tasks[0].title, "Buy groceries")

    def test_update_task(self):
        """User can update a task title and description."""
        task = self.manager.create_task("Old title", "old desc")
        updated = self.manager.update_task(task.id, "New title", "new desc")

        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "new desc")

    def test_delete_task(self):
        """User can delete a task."""
        task = self.manager.create_task("Task to delete", "")
        success = self.manager.delete_task(task.id)

        self.assertTrue(success)
        self.assertTrue(self.manager.is_empty())
```

## Data Persistence

**Phase I**: No persistence. All data is lost when the application exits.

**Expected Behavior**:
```
$ python -m src
(user creates tasks, exits)
$ python -m src
(no tasks; fresh start)
```

**Phase II** (out of scope): Will implement file-based or database persistence via new layer without modifying Phase I code.

## Common Issues & Troubleshooting

### Python Version Error

```
python -m src
# Error: This program requires Python 3.13+
```

**Solution**: Ensure Python 3.13+ is installed.
```bash
python --version
```

### Module Not Found

```
ModuleNotFoundError: No module named 'src'
```

**Solution**: Ensure you're running from project root:
```bash
cd /path/to/todo-in-mem-app-h-2-ph-1
python -m src
```

### Invalid Input Errors

All invalid input is validated and re-prompts the user. No data loss occurs.

```
Select an option (1-6): abc
✗ Error: Please enter a number.

Select an option (1-6): 1
Task title:
✗ Error: Title cannot be empty.

Task title: Buy groceries
...
```

## Development Notes

- **No external dependencies**: All imports are from Python stdlib (`datetime`, `dataclasses`, `typing`)
- **Type safety**: All functions have complete type hints
- **Docstrings**: All functions have Google-style docstrings
- **PEP 8 Compliance**: Code follows PEP 8 style guidelines
- **Testability**: Each component can be tested independently

---

**Version**: 1.0.0 | **Created**: 2026-01-07
