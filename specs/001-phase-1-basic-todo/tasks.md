# Tasks: Phase I - Basic Todo Application

**Input**: Design documents from `/specs/001-phase-1-basic-todo/`
**Prerequisites**: plan.md (implementation architecture), spec.md (user stories and requirements)
**Tests**: Test cases are integrated within each user story phase (test-first approach per spec requirement)

**Organization**: Tasks are grouped by phase (Setup, Foundation, User Story phases) and organized by user story priority to enable independent implementation and delivery.

---

## Phase 1: Setup (Project Initialization)

**Purpose**: Initialize Python project structure, configuration, and basic scaffolding

**Blockers**: None (can start immediately)

### Setup Tasks

- [ ] T001 Create project directory structure per plan.md (src/, tests/unit/, tests/integration/)
- [ ] T002 Create pyproject.toml with Python 3.13+ requirement and UV configuration
- [ ] T003 [P] Create src/__init__.py package marker
- [ ] T004 [P] Create tests/__init__.py and tests/unit/__init__.py package markers
- [ ] T005 [P] Create tests/integration/__init__.py package marker
- [ ] T006 [P] Create .gitignore with Python standard patterns (__pycache__, *.pyc, .pytest_cache)

**Expected Output**:
- Project structure ready with all directories
- pyproject.toml configured for Python 3.13+, UV, and stdlib-only
- All __init__.py files present
- .gitignore configured

---

## Phase 2: Foundational Components (Blocking Prerequisites)

**Purpose**: Core components that MUST be complete before ANY user story implementation

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Task Data Model Foundation

- [ ] T007 Implement Task dataclass in src/models.py per plan.md section "Task Model"
  - Fields: id (int), title (str), description (str), completed (bool), created_at (datetime)
  - Include format_display() method returning [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
  - Full type hints on class and all methods
  - Google-style docstrings on class and format_display() method
  - Reference: plan.md "Task Model" section, spec.md "Key Entities" section

- [ ] T008 Implement TaskManager class foundation in src/manager.py per plan.md section "Task Manager"
  - __init__() method initializing empty tasks dict and _next_id counter
  - Full type hints on __init__
  - Docstring on class explaining in-memory storage
  - Reference: plan.md "Task Manager" section

### Input Validation Foundation

- [ ] T009 Implement ValidationError exception in src/validators.py
  - Custom exception class for all validation failures
  - Reference: plan.md "Input Validation" section

- [ ] T010 Implement all validation functions in src/validators.py per plan.md
  - validate_title(title: str) → None (1-200 chars, non-empty)
  - validate_description(description: str) → None (max 1000 chars)
  - validate_menu_choice(choice: str) → int (1-6)
  - validate_task_id(task_id_str: str) → int
  - validate_confirmation(response: str) → bool
  - All raise ValidationError with user-friendly messages
  - Full type hints and Google-style docstrings on all functions
  - Reference: plan.md "Input Validation" section, spec.md "Input Validation Rules"

### CLI Foundation

- [ ] T011 [P] Create CLI class foundation in src/cli.py per plan.md
  - __init__(manager: TaskManager) constructor
  - MENU_PROMPT constant with all 6 menu options
  - Full type hints and Google-style docstring on class
  - Reference: plan.md "CLI Interface" section

- [ ] T012 [P] Implement utility functions in src/utils.py per plan.md
  - clear_screen() function (cross-platform)
  - prompt_for_input(message: str) → str function
  - Full type hints and Google-style docstrings on all functions
  - Reference: plan.md "Utilities" section

### Application Entry Point

- [ ] T013 [P] Create src/__main__.py entry point per plan.md
  - main() function that initializes TaskManager and CLI
  - Calls cli.run() to start application loop
  - Full type hints and Google-style docstring
  - Reference: plan.md "Application Entry Point" section

**Checkpoint**: Foundation components ready - all user story implementation can now begin

---

## Phase 3: User Story 1 - Create a New Task (Priority: P1) 🎯 MVP

**Goal**: Users can quickly add a new task with title and optional description. Core functionality that enables all other features.

**Independent Test Criteria**:
- Can create task via menu option 1 with title
- Can optionally provide description
- New task appears in task list with unique ID, "Not Done" status, and current timestamp
- Can create multiple tasks and each gets sequential ID

**Acceptance Scenarios** (from spec.md):
- Scenario 1: Menu selection 1 prompts for title
- Scenario 2: After title, user can enter description or press Enter to skip
- Scenario 3: Task stored with unique ID, "Not Done" status, and current timestamp
- Scenario 4: Task displays in list as [ID] Title (Not Done) - Created: YYYY-MM-DD HH:MM:SS

### User Story 1 - Task Creation Implementation

- [ ] T014 [US1] Implement TaskManager.create_task(title, description) in src/manager.py
  - Takes title (str) and optional description (str = "")
  - Returns Task with auto-incremented ID
  - Sets completed = False, created_at = datetime.now()
  - Stores in self.tasks[id]
  - Increments _next_id for next task
  - Full type hints: (str, str = "") → Task
  - Reference: plan.md "Task Manager" section, spec.md User Story 1

- [ ] T015 [US1] Implement CLI._add_task() in src/cli.py per plan.md section "CLI Interface"
  - Prompts for task title using prompt_for_input("Task title: ")
  - Validates title with validate_title()
  - Prompts for optional description using prompt_for_input("Description (press Enter to skip): ")
  - Validates description with validate_description()
  - Calls manager.create_task(title, description)
  - Displays success message: _success(f"Task {task.id} created.")
  - Catches ValidationError and displays _error() with message
  - Returns to menu on completion
  - Full type hints and Google-style docstring
  - Reference: plan.md "CLI Interface" section, spec.md User Story 1 Acceptance Scenarios

- [ ] T016 [US1] Implement CLI._display_menu() and run() in src/cli.py per plan.md
  - run() method that displays menu in loop
  - _display_menu() prompts for menu choice and routes to handlers
  - Validates menu choice with validate_menu_choice()
  - Routes menu option 1 to _add_task()
  - Catches ValidationError and displays error
  - Continues loop until user selects exit
  - Full type hints and Google-style docstrings
  - Reference: plan.md "CLI Interface" section, spec.md User Story 1

### User Story 1 - Tests

- [ ] T017 [US1] Create unit tests for Task model in tests/unit/test_models.py
  - Test Task dataclass creation with all fields
  - Test format_display() returns correct format: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
  - Test format_display() shows "Not Done" when completed=False
  - Test format_display() shows "Done" when completed=True
  - Test created_at timestamp formatting (YYYY-MM-DD HH:MM:SS)
  - Test Task equality when fields match
  - Reference: spec.md Acceptance Scenarios, plan.md "Task Model" section

- [ ] T018 [US1] Create unit tests for TaskManager.create_task in tests/unit/test_manager.py
  - Test create_task() returns Task with auto-incremented ID
  - Test first task gets ID 1, second gets ID 2, etc.
  - Test task stored with completed=False
  - Test task created_at is set (roughly now, within 1 second)
  - Test created_at is immutable (set once, never changes)
  - Test get_all_tasks() includes newly created task
  - Reference: spec.md User Story 1, plan.md "Task Manager" section

- [ ] T019 [US1] Create unit tests for validators in tests/unit/test_validators.py
  - Test validate_title() accepts 1-200 chars
  - Test validate_title() rejects empty string
  - Test validate_title() rejects whitespace-only string
  - Test validate_title() rejects > 200 chars
  - Test validate_description() accepts 0-1000 chars
  - Test validate_description() rejects > 1000 chars
  - Test validate_menu_choice() accepts 1-6
  - Test validate_menu_choice() rejects non-integers
  - Test validate_menu_choice() rejects 0 or 7
  - Reference: spec.md "Input Validation Rules", plan.md "Input Validation" section

- [ ] T020 [US1] Create integration test for add task flow in tests/integration/test_app_flow.py
  - Test full flow: create task → view task list → verify task appears
  - Test task displays in correct format with ID, title, status, timestamp
  - Test multiple tasks display in ID order
  - Test created_at timestamp is YYYY-MM-DD HH:MM:SS format
  - Reference: spec.md User Story 1 Acceptance Scenarios

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all tasks at a glance with status indicators and creation timestamps to understand what's captured.

**Independent Test Criteria**:
- Can view task list via menu option 2
- All tasks display with format [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
- Tasks display in ID order (sequential)
- When no tasks exist, displays "No tasks yet."

**Acceptance Scenarios** (from spec.md):
- Scenario 1: Menu option 2 displays all tasks in numbered list
- Scenario 2: Each task shows [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
- Scenario 3: Empty list shows "No tasks yet."
- Scenario 4: Task IDs are sequential and match creation order

### User Story 2 - Task View Implementation

- [ ] T021 [US2] Implement TaskManager.get_all_tasks() in src/manager.py
  - Returns list of all Task objects
  - Sorted by task ID ascending
  - Return type: List[Task]
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section, spec.md User Story 2

- [ ] T022 [US2] Implement TaskManager.is_empty() in src/manager.py
  - Returns True if tasks dict is empty, False otherwise
  - Return type: bool
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section

- [ ] T023 [US2] Implement CLI._view_tasks() in src/cli.py per plan.md section "CLI Interface"
  - Calls manager.is_empty() to check for tasks
  - If empty, prints "No tasks yet."
  - If not empty, calls manager.get_all_tasks() and iterates
  - For each task, prints task.format_display()
  - Returns to menu after display
  - Full type hints and Google-style docstring
  - Reference: plan.md "CLI Interface" section, spec.md User Story 2 Acceptance Scenarios

- [ ] T024 [US2] Route menu option 2 to _view_tasks() in CLI._display_menu()
  - Add elif choice == 2 condition to route to _view_tasks()
  - Reference: plan.md "CLI Interface" section, spec.md User Story 2

### User Story 2 - Tests

- [ ] T025 [US2] Create unit tests for TaskManager in tests/unit/test_manager.py
  - Test get_all_tasks() returns list sorted by ID
  - Test get_all_tasks() on empty manager returns []
  - Test get_all_tasks() returns tasks in creation order
  - Test is_empty() returns True on empty manager
  - Test is_empty() returns False when tasks exist
  - Reference: spec.md User Story 2, plan.md "Task Manager" section

- [ ] T026 [US2] Create integration test for view tasks flow in tests/integration/test_app_flow.py
  - Test view empty task list displays "No tasks yet."
  - Test create task then view displays it correctly
  - Test create multiple tasks then view displays all in ID order
  - Test task format matches spec: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
  - Reference: spec.md User Story 2 Acceptance Scenarios

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status to indicate progress on their work.

**Independent Test Criteria**:
- Can toggle task status via menu option 3 with task ID
- Status flips: "Not Done" ↔ "Done"
- Task list shows updated status on next view
- Invalid IDs show error without crashing

**Acceptance Scenarios** (from spec.md):
- Scenario 1: Menu option 3 prompts for task ID
- Scenario 2: Valid ID toggles status
- Scenario 3: Task list displays updated status
- Scenario 4: Invalid ID displays error and returns to menu

### User Story 3 - Task Completion Implementation

- [ ] T027 [US3] Implement TaskManager.toggle_task_completion(task_id) in src/manager.py
  - Takes task_id (int)
  - Returns updated Task if found, None otherwise
  - Flips task.completed boolean (not → Done or Done → not)
  - Return type: Optional[Task]
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section, spec.md User Story 3

- [ ] T028 [US3] Implement CLI._toggle_task() in src/cli.py per plan.md
  - Checks manager.is_empty(); if so displays error and returns
  - Prompts for task ID using prompt_for_input("Task ID: ")
  - Validates task ID with validate_task_id()
  - Calls manager.toggle_task_completion(task_id)
  - If None returned, displays error "Task ID [X] not found. Please check the task list."
  - If success, displays success "Task [X] marked as [Done/Not Done]."
  - Catches ValidationError and displays error
  - Returns to menu
  - Full type hints and Google-style docstring
  - Reference: plan.md "CLI Interface" section, spec.md User Story 3 Acceptance Scenarios

- [ ] T029 [US3] Route menu option 3 to _toggle_task() in CLI._display_menu()
  - Add elif choice == 3 condition to route to _toggle_task()
  - Reference: plan.md "CLI Interface" section, spec.md User Story 3

### User Story 3 - Tests

- [ ] T030 [US3] Create unit tests for toggle_task_completion in tests/unit/test_manager.py
  - Test toggle_task_completion() flips False → True
  - Test toggle_task_completion() flips True → False
  - Test toggle_task_completion() on non-existent ID returns None
  - Test returned task has flipped completion status
  - Reference: spec.md User Story 3, plan.md "Task Manager" section

- [ ] T031 [US3] Create integration test for mark complete flow in tests/integration/test_app_flow.py
  - Test create task (status Not Done) → toggle → view (status Done)
  - Test toggle Done → Not Done
  - Test invalid task ID displays error
  - Test empty task list error message
  - Reference: spec.md User Story 3 Acceptance Scenarios

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Users can refine task titles and descriptions after creation without recreating the task.

**Independent Test Criteria**:
- Can update task via menu option 4 with task ID
- Can update title and/or description
- Updated task appears in list with new content
- Invalid IDs show error without crashing
- Can keep current values by pressing Enter

**Acceptance Scenarios** (from spec.md):
- Scenario 1: Menu option 4 prompts for task ID
- Scenario 2: Display current title and description
- Scenario 3: Prompt for new title; update if provided, keep if Enter pressed
- Scenario 4: Prompt for new description; update if provided, keep if Enter pressed
- Scenario 5: Task list shows updated content
- Scenario 6: Invalid ID displays error

### User Story 4 - Task Update Implementation

- [ ] T032 [US4] Implement TaskManager.get_task(task_id) in src/manager.py
  - Takes task_id (int)
  - Returns Task if found, None otherwise
  - Return type: Optional[Task]
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section, spec.md User Story 4

- [ ] T033 [US4] Implement TaskManager.update_task(task_id, title, description) in src/manager.py
  - Takes task_id (int), title (Optional[str]), description (Optional[str])
  - Updates title if title is not None
  - Updates description if description is not None
  - Returns updated Task if found, None otherwise
  - Return type: Optional[Task]
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section, spec.md User Story 4

- [ ] T034 [US4] Implement CLI._update_task() in src/cli.py per plan.md
  - Checks manager.is_empty(); if so displays error and returns
  - Prompts for task ID using prompt_for_input("Task ID: ")
  - Validates task ID with validate_task_id()
  - Calls manager.get_task(task_id) and checks for None
  - If not found, displays error "Task ID [X] not found. Please check the task list."
  - Displays current title and description
  - Prompts for new title with "New title (press Enter to keep current): "
  - If input provided, validates with validate_title(); if empty input, sets to None
  - Prompts for new description with "New description (press Enter to keep current): "
  - If input provided, validates with validate_description(); if empty input, sets to None
  - Calls manager.update_task(task_id, title_input, description_input)
  - Displays success "Task [X] updated."
  - Catches ValidationError and displays error
  - Returns to menu
  - Full type hints and Google-style docstring
  - Reference: plan.md "CLI Interface" section, spec.md User Story 4 Acceptance Scenarios

- [ ] T035 [US4] Route menu option 4 to _update_task() in CLI._display_menu()
  - Add elif choice == 4 condition to route to _update_task()
  - Reference: plan.md "CLI Interface" section, spec.md User Story 4

### User Story 4 - Tests

- [ ] T036 [US4] Create unit tests for update functionality in tests/unit/test_manager.py
  - Test update_task() modifies title correctly
  - Test update_task() modifies description correctly
  - Test update_task() can update both title and description
  - Test update_task() with None values doesn't change those fields
  - Test update_task() on non-existent ID returns None
  - Test get_task() returns correct task
  - Test get_task() on non-existent ID returns None
  - Reference: spec.md User Story 4, plan.md "Task Manager" section

- [ ] T037 [US4] Create integration test for update task flow in tests/integration/test_app_flow.py
  - Test create task → update title → view (verify title updated)
  - Test create task → update description → view (verify description updated)
  - Test update both title and description simultaneously
  - Test cancel update by pressing Enter (values unchanged)
  - Test invalid task ID displays error
  - Reference: spec.md User Story 4 Acceptance Scenarios

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Users can remove tasks that are no longer relevant.

**Independent Test Criteria**:
- Can delete task via menu option 5 with task ID
- Deletion requires confirmation (yes/no)
- Deleted task no longer appears in list
- Cancel deletion keeps task intact
- Invalid IDs show error without crashing

**Acceptance Scenarios** (from spec.md):
- Scenario 1: Menu option 5 prompts for task ID
- Scenario 2: Confirmation prompt shown ("Are you sure? (yes/no)")
- Scenario 3: "yes" removes task from list
- Scenario 4: "no" cancels and keeps task
- Scenario 5: Invalid ID displays error

### User Story 5 - Task Deletion Implementation

- [ ] T038 [US5] Implement TaskManager.delete_task(task_id) in src/manager.py
  - Takes task_id (int)
  - Removes task from self.tasks[task_id]
  - Returns True if deleted, False if not found
  - Return type: bool
  - Full type hints and Google-style docstring
  - Reference: plan.md "Task Manager" section, spec.md User Story 5

- [ ] T039 [US5] Implement CLI._delete_task() in src/cli.py per plan.md
  - Checks manager.is_empty(); if so displays error and returns
  - Prompts for task ID using prompt_for_input("Task ID: ")
  - Validates task ID with validate_task_id()
  - Calls manager.get_task(task_id) and checks for None
  - If not found, displays error "Task ID [X] not found. Please check the task list."
  - Prompts for confirmation "Are you sure? (yes/no): "
  - Validates confirmation with validate_confirmation()
  - If True, calls manager.delete_task(task_id) and displays "Task [X] deleted."
  - If False, displays "Deletion cancelled."
  - Catches ValidationError and displays error
  - Returns to menu
  - Full type hints and Google-style docstring
  - Reference: plan.md "CLI Interface" section, spec.md User Story 5 Acceptance Scenarios

- [ ] T040 [US5] Route menu option 5 to _delete_task() in CLI._display_menu()
  - Add elif choice == 5 condition to route to _delete_task()
  - Reference: plan.md "CLI Interface" section, spec.md User Story 5

### User Story 5 - Tests

- [ ] T041 [US5] Create unit tests for delete functionality in tests/unit/test_manager.py
  - Test delete_task() returns True on successful delete
  - Test delete_task() returns False on non-existent ID
  - Test deleted task no longer in get_all_tasks()
  - Test delete_task() reduces task count
  - Reference: spec.md User Story 5, plan.md "Task Manager" section

- [ ] T042 [US5] Create integration test for delete task flow in tests/integration/test_app_flow.py
  - Test create task → delete with "yes" → view (task gone)
  - Test create task → delete with "no" → view (task still there)
  - Test invalid task ID displays error
  - Test deletion actually removes task (not just hides it)
  - Reference: spec.md User Story 5 Acceptance Scenarios

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Edge cases, error handling improvements, and comprehensive test coverage

### Edge Case Handling

- [ ] T043 Empty task list handling - all menu options check is_empty()
  - Options 3, 4, 5 (modify operations) display error: "No tasks to modify. Create a task first."
  - Option 2 (view) displays "No tasks yet."
  - Tests verify error messages on empty list
  - Reference: spec.md "Edge Cases"

- [ ] T044 Invalid menu option handling in CLI._display_menu()
  - Test invalid menu choices (0, 7, non-integer, empty)
  - All invalid options display error and redisplay menu
  - Reference: spec.md "Edge Cases"

- [ ] T045 Task ID boundaries and edge cases
  - Test accessing task with ID 0 (not found)
  - Test accessing task with ID greater than max (not found)
  - Test accessing task by string instead of int (validation error)
  - Reference: spec.md "Edge Cases"

### Comprehensive Error Messages

- [ ] T046 Verify all ValidationError messages are user-friendly
  - Title validation errors: "Title cannot be empty." and "Title must be 200 characters or less."
  - Description validation errors: "Description must be 1000 characters or less."
  - Menu choice errors: "Invalid option. Please select 1-6." or "Please enter a number."
  - Task ID not found errors: "Task ID [X] not found. Please check the task list."
  - Empty task list errors: "No tasks to modify. Create a task first."
  - Confirmation errors: "Please enter 'yes' or 'no'."
  - Reference: spec.md "Input Validation Rules", plan.md "Error Handling Strategy"

### Application Flow Verification

- [ ] T047 Full end-to-end application flow test in tests/integration/
  - Start app → create task → view → mark complete → update → view → delete → view empty
  - Verify each action produces expected output
  - Verify error handling at each step
  - Reference: spec.md all acceptance scenarios, plan.md "Data Flow"

### Code Quality Verification

- [ ] T048 [P] Verify all modules have complete type hints
  - All function parameters have type hints
  - All function return types specified
  - No bare `Any` types (except where unavoidable)
  - Reference: spec.md "Quality Principles", plan.md "Type Hints"

- [ ] T049 [P] Verify all public functions/classes have docstrings
  - Task class docstring
  - TaskManager class and all methods docstrings
  - CLI class and all methods docstrings
  - All validator functions docstrings
  - All utility functions docstrings
  - Format: Google-style docstrings per constitution
  - Reference: spec.md "Quality Principles", plan.md "Code Quality"

- [ ] T050 [P] Verify PEP 8 compliance
  - Line length ≤ 100 characters (or 120 for long lines)
  - Proper spacing and indentation
  - Module-level imports at top
  - Class definitions with blank lines
  - Reference: spec.md "Quality Principles", plan.md "Code Quality"

### Final Integration & Acceptance

- [ ] T051 Run all unit tests (tests/unit/) and verify passing
  - test_models.py: All Task model tests passing
  - test_manager.py: All TaskManager tests passing
  - test_validators.py: All validation function tests passing
  - Reference: Phase 3-7 test tasks

- [ ] T052 Run all integration tests (tests/integration/) and verify passing
  - test_app_flow.py: All end-to-end workflow tests passing
  - Reference: Phase 3-7 integration test tasks

- [ ] T053 Run application and verify all user stories work end-to-end
  - Option 1 (Add Task) creates task with auto-ID
  - Option 2 (View Tasks) displays all tasks in correct format
  - Option 3 (Mark Complete) toggles status
  - Option 4 (Update Task) modifies title/description
  - Option 5 (Delete Task) removes task with confirmation
  - Option 6 (Exit) closes application gracefully
  - Reference: spec.md all user stories

---

## Task Dependency Graph

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundation) [BLOCKS all user stories]
    ├─ Task Model (T007-T008)
    ├─ Validators (T009-T010)
    ├─ CLI Foundation (T011-T012)
    └─ Entry Point (T013)
    ↓
Phase 3 (US1: Create Task) [INDEPENDENT - can run in parallel with other stories after Phase 2]
    ├─ TaskManager.create_task (T014)
    ├─ CLI._add_task (T015)
    ├─ Menu routing (T016)
    └─ Tests (T017-T020)
    ↓
Phase 4 (US2: View Tasks) [INDEPENDENT - depends on Phase 2 only]
    ├─ TaskManager.get_all_tasks + is_empty (T021-T022)
    ├─ CLI._view_tasks (T023)
    ├─ Menu routing (T024)
    └─ Tests (T025-T026)
    ↓
Phase 5 (US3: Mark Complete) [INDEPENDENT]
    ├─ TaskManager.toggle_task_completion (T027)
    ├─ CLI._toggle_task (T028)
    ├─ Menu routing (T029)
    └─ Tests (T030-T031)
    ↓
Phase 6 (US4: Update Task) [INDEPENDENT]
    ├─ TaskManager.get_task + update_task (T032-T033)
    ├─ CLI._update_task (T034)
    ├─ Menu routing (T035)
    └─ Tests (T036-T037)
    ↓
Phase 7 (US5: Delete Task) [INDEPENDENT]
    ├─ TaskManager.delete_task (T038)
    ├─ CLI._delete_task (T039)
    ├─ Menu routing (T040)
    └─ Tests (T041-T042)
    ↓
Phase 8 (Polish & Acceptance)
    ├─ Edge case handling (T043-T045)
    ├─ Error messages (T046)
    ├─ Full E2E flow (T047)
    ├─ Code quality (T048-T050)
    └─ Final acceptance (T051-T053)
```

## Parallel Execution Opportunities

### After Phase 2 (Foundation), the following can run in parallel:

**Parallel Group 1** (User Story Implementation):
- Phase 3 (US1: Create Task)
- Phase 4 (US2: View Tasks)
- Phase 5 (US3: Mark Complete)
- Phase 6 (US4: Update Task)
- Phase 7 (US5: Delete Task)

**Rationale**: All five user stories depend only on Phase 2 foundation components. No user story depends on another user story being complete. Each story can be implemented, tested, and integrated independently.

### Parallel Execution Example:

```
Timeline:
Day 1: Phase 1 (Setup) + Phase 2 (Foundation)
       ↓
Day 2-3: Phase 3, 4, 5, 6, 7 run in PARALLEL
         - Dev 1: Implement US1 (Create Task) + tests
         - Dev 2: Implement US2 (View Tasks) + tests
         - Dev 3: Implement US3 (Mark Complete) + tests
         - Dev 4: Implement US4 (Update Task) + tests
         - Dev 5: Implement US5 (Delete Task) + tests
       ↓
Day 4: Phase 8 (Polish) - integration, edge cases, final acceptance
```

**Estimated Task Counts:**
- Phase 1: 6 tasks (setup)
- Phase 2: 7 tasks (foundation)
- Phase 3: 7 tasks (US1)
- Phase 4: 4 tasks (US2)
- Phase 5: 4 tasks (US3)
- Phase 6: 5 tasks (US4)
- Phase 7: 5 tasks (US5)
- Phase 8: 9 tasks (polish)
- **Total: 47 tasks**

**Parallelizable Tasks (can run simultaneously within Phase):** ≈ 15 tasks with [P] marker

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)

**Phase 3 (US1: Create Task) alone delivers an MVP**:
- User can create a task with title and description
- Task is stored in memory with unique ID
- Task displays in list with proper format

**This MVP is independently valuable** because:
- Users can capture tasks (core value)
- Task persistence in memory during session (meets Phase I requirement)
- Foundation for expanding to other features

### Incremental Delivery

1. **Sprint 1**: Phase 1 + Phase 2 (Setup + Foundation) - all blocking
2. **Sprint 2**: Phase 3 (Create Task) - MVP deliverable
3. **Sprint 3**: Phase 4 (View Tasks) - expand view capabilities
4. **Sprint 4**: Phase 5 + 6 (Mark Complete + Update) - core features
5. **Sprint 5**: Phase 7 (Delete Task) - cleanup features
6. **Sprint 6**: Phase 8 (Polish + Acceptance) - final testing & edge cases

### Test-First Approach

Each user story includes:
1. Unit tests for individual functions (T0XX tests)
2. Integration tests for full user story flow (T0XX tests)
3. Tests are written BEFORE or ALONGSIDE implementation
4. All acceptance scenarios from spec.md have corresponding test cases

---

## Constitution Compliance

✅ **Principle I (Spec-Driven Development)**: Every task references spec.md requirements and plan.md architecture sections. No invention beyond specification.

✅ **Principle II (No Manual Coding)**: Tasks are atomic enough for agent implementation without human coding.

✅ **Principle III (No Feature Invention)**: Every task maps directly to user story or spec requirement.

✅ **Principle IV (Phase Governance)**: Phase I only; no future-phase decisions in any task.

✅ **Principle VI (Quality Principles)**: All tasks include type hints, docstrings (Google style), PEP 8, and test-first approach requirements.

---

**Version**: 1.0.0 | **Created**: 2026-01-07 | **Status**: Ready for Implementation
