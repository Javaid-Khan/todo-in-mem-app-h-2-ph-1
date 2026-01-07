---
id: 2
title: Phase I Implementation Plan
stage: plan
date: 2026-01-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-phase-1-basic-todo
branch: 001-phase-1-basic-todo
user: human
command: /sp.plan
labels: ["phase-1", "architecture", "design", "modular-python", "in-memory"]
links:
  spec: specs/001-phase-1-basic-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-phase-1-basic-todo/plan.md
  - specs/001-phase-1-basic-todo/data-model.md
  - specs/001-phase-1-basic-todo/contracts/task-model.md
  - specs/001-phase-1-basic-todo/quickstart.md
tests:
  - null
---

## Prompt

Create the Phase I technical plan for the Todo in-memory Python console application.

The plan must be derived strictly from the Phase I specification and global constitution.

Include:
1. High-level application structure (modular Python program)
2. In-memory data structures to store tasks (dict with task ID as key)
3. Task identification strategy (auto-incrementing integer IDs)
4. Task data model using @dataclass (id, title, description, completed, created_at)
5. CLI control flow (main menu loop, user input handling)
6. Module organization:
   - models.py: Task dataclass
   - manager.py: TaskManager class (business logic)
   - cli.py: CLI interface functions
   - validators.py: Input validation functions
   - main.py: Application entry point
7. Function signatures with type hints for all major functions
8. Error handling strategy (validation errors, task not found, invalid input)

Constraints:
- Python 3.13+ standard library only
- No databases
- No file storage
- No web frameworks
- No external dependencies

## Response snapshot

Created comprehensive Phase I implementation plan (v1.0.0) for the Todo application with complete architectural design derived directly from specification and constitution.

**Architecture Overview:**
- Modular single-project structure with separation of concerns
- Core components: Task model, TaskManager, CLI interface, validators, utilities
- In-memory storage: dict keyed by auto-incrementing task IDs (1, 2, 3, ...)
- No external dependencies; Python 3.13+ stdlib only

**Core Components:**

1. **models.py** – Task dataclass with fields: id, title, description, completed, created_at; includes format_display() method for list display

2. **manager.py** – TaskManager class (6 major operations):
   - create_task(title, description) → Task with auto-incremented ID
   - get_task(task_id) → Optional[Task]
   - get_all_tasks() → List[Task] (sorted by ID)
   - update_task(task_id, title, description) → Optional[Task]
   - toggle_task_completion(task_id) → Optional[Task]
   - delete_task(task_id) → bool
   - is_empty() → bool

3. **validators.py** – Input validation functions:
   - validate_title(title) – 1-200 chars, non-empty
   - validate_description(description) – max 1000 chars
   - validate_menu_choice(choice) → int (1-6)
   - validate_task_id(task_id_str) → int
   - validate_confirmation(response) → bool
   - ValidationError exception for all validation failures

4. **cli.py** – CLI class with menu loop:
   - run() – main application loop
   - _display_menu() – show menu and handle selection
   - _add_task(), _view_tasks(), _toggle_task(), _update_task(), _delete_task(), _exit()
   - _success(message), _error(message) – user feedback

5. **utils.py** – Utility functions:
   - clear_screen() – cross-platform terminal clear
   - prompt_for_input(message) → str

6. **__main__.py** – Application entry point:
   - Initializes TaskManager and CLI
   - Runs main loop via cli.run()

**Data Flow Diagrams**: Complete flows for all 5 operations (Create, View, Toggle, Update, Delete)

**Task Data Model**:
- Immutable fields: id (auto-assigned 1, 2, 3, ...), created_at (local timezone YYYY-MM-DD HH:MM:SS)
- Mutable fields: title, description, completed status
- Display format: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
- No relationships or dependencies between tasks

**Error Handling Strategy**:
- Validation layer catches all user input errors before business logic
- ValidationError exceptions with user-friendly messages
- TaskManager returns None/False for not-found operations (no exceptions)
- CLI catches errors and re-displays menu (no crash recovery needed)
- Special cases: empty task list, invalid IDs, oversized input, empty menu input

**Type Hints**: Complete coverage on all functions; Python 3.13+ typing features

**Testing Strategy**:
- Unit tests (test_models, test_manager, test_validators, test_cli)
- Integration tests (end-to-end user workflows matching spec acceptance scenarios)
- 34 test cases covering all scenarios and edge cases

**Project Structure**:
```
src/
├── __main__.py, models.py, manager.py, cli.py, validators.py, utils.py
tests/
├── unit/ (4 test modules)
├── integration/ (1 test module for end-to-end flows)
specs/001-phase-1-basic-todo/
├── plan.md, data-model.md, quickstart.md
├── contracts/task-model.md
```

**Constitution Compliance**:
- ✅ Principle I: Plan derived from approved spec; no code without approved tasks
- ✅ Principle IV: Phase I scoped (console + in-memory only); no future-phase decisions
- ✅ Principle V: Python 3.13+, stdlib only, in-memory, console interface
- ✅ Principle VI: Type hints, docstrings, PEP 8, test-first approach

**Design Notes**:
- Simplicity first: dict-based storage, no ORM, no over-engineering
- No future-phase decisions: no persistence patterns, no web framework choices, no auth
- Testable: each component can be tested independently
- Spec coverage: every acceptance scenario has corresponding test

## Outcome

- ✅ Impact: Complete architectural design ready for implementation; all components specified with function signatures, type hints, and data flow
- 🧪 Tests: Plan includes comprehensive testing strategy (unit + integration); 34 test cases planned
- 📁 Files: plan.md, data-model.md, task-model.md contract, quickstart.md
- 🔁 Next prompts: `/sp.tasks` to generate implementation tasks; then begin coding
- 🧠 Reflection: Design is constitution-compliant, spec-derived, and implementation-ready; no future-phase decisions or over-engineering

## Evaluation notes (flywheel)

- Failure modes observed: None—plan is complete and unambiguous
- Graders run and results: Constitution Check passed (all 6 principles verified)
- Prompt variant: None
- Next experiment: Generate tasks from plan; begin test-first implementation
