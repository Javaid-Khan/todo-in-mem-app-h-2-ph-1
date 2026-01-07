# Feature Specification: Phase I - Basic Todo Application

**Feature Branch**: `001-phase-1-basic-todo`
**Created**: 2026-01-07
**Status**: Draft
**Constitution Compliance**: Aligns with Principles I, IV, V, VI—Spec-Driven Development, Phase Governance, Technology Constraints (Phase I), and Quality Principles

## Overview

Phase I delivers a single-user, console-based in-memory todo application. Users can create, view, update, delete, and toggle task completion status through a menu-driven CLI interface. This phase establishes the core domain model and interaction patterns for all future phases. **No persistence, no web interface, no authentication, no external dependencies.**

## User Scenarios & Testing

### User Story 1 - Create a New Task (Priority: P1)

Users need to quickly add a new task with a title and optional description. This is the primary value delivery: capturing tasks for later review.

**Why this priority**: Core functionality. Without the ability to create tasks, the application has no purpose. P1.

**Independent Test**: Can be tested in isolation by: (1) entering the "Add Task" menu option, (2) providing a title, (3) verifying the task appears in the task list with a unique ID and "Not Done" status. Delivers the primary value of task capture.

**Acceptance Scenarios**:

1. **Given** the application is running and showing the main menu, **When** the user selects option "1" (Add Task), **Then** the system prompts for a task title
2. **Given** the user has entered a task title, **When** the system prompts for a description, **Then** the user can either enter a description or press Enter to skip
3. **Given** the user completes the add task flow, **When** control returns to the main menu, **Then** the new task is stored in memory with a unique ID, current timestamp, and "Not Done" status
4. **Given** a task is created, **When** the user views the task list, **Then** the task appears with format: `[ID] Title (Not Done) - Created: YYYY-MM-DD HH:MM:SS`

---

### User Story 2 - View All Tasks (Priority: P1)

Users need to see all tasks at a glance with clear status indicators and creation timestamps to understand what has been captured.

**Why this priority**: Core functionality. Users must be able to review all tasks. Without this, task creation is useless. P1.

**Independent Test**: Can be tested in isolation by: (1) creating at least one task, (2) selecting "View Tasks," (3) verifying the task list displays all tasks with status and timestamps. Delivers the core view functionality.

**Acceptance Scenarios**:

1. **Given** the application is running and there are tasks in memory, **When** the user selects option "2" (View Tasks), **Then** all tasks are displayed in a numbered list
2. **Given** tasks exist with different completion statuses, **When** the task list is displayed, **Then** each task shows `[ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS` format
3. **Given** the task list is empty, **When** the user selects View Tasks, **Then** the system displays "No tasks yet."
4. **Given** multiple tasks are displayed, **When** the user reviews the list, **Then** task IDs are sequential and correspond to the order they were created

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P1)

Users need to toggle task completion status to indicate progress on their work.

**Why this priority**: Core functionality. Task status tracking is essential for task management. P1.

**Independent Test**: Can be tested in isolation by: (1) creating a task, (2) selecting "Mark Complete" and providing the task ID, (3) verifying status changes to "Done," (4) repeating to toggle back to "Not Done." Delivers task status tracking.

**Acceptance Scenarios**:

1. **Given** a task exists with status "Not Done", **When** the user selects option "3" (Mark Complete/Incomplete), **Then** the system prompts for a task ID
2. **Given** the user provides a valid task ID, **When** the system finds the task, **Then** the status toggles: "Not Done" → "Done" or "Done" → "Not Done"
3. **Given** the task status changes, **When** control returns to the main menu, **Then** the task list displays the updated status on next view
4. **Given** the user provides an invalid task ID, **When** the system attempts to toggle, **Then** an error message is displayed and the menu returns without changes

---

### User Story 4 - Update Task Details (Priority: P2)

Users need to refine task titles and descriptions after creation without recreating the task.

**Why this priority**: Important quality-of-life feature. Enables task refinement. P2.

**Independent Test**: Can be tested in isolation by: (1) creating a task, (2) selecting "Update Task" with a task ID, (3) providing a new title and/or description, (4) verifying the task list shows updated content. Delivers task editing capability.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** the user selects option "4" (Update Task), **Then** the system prompts for a task ID
2. **Given** the user provides a valid task ID, **When** the system finds the task, **Then** the user is shown the current title and description
3. **Given** the current values are displayed, **When** the user enters a new title, **Then** the task title is updated if the input is valid
4. **Given** the title is updated, **When** the user is prompted for a new description, **Then** the user can update the description or press Enter to keep the current one
5. **Given** the user completes the update, **When** control returns to the main menu, **Then** the task list displays the updated task content
6. **Given** the user provides an invalid task ID, **When** the system attempts to find the task, **Then** an error message is displayed and the menu returns without changes

---

### User Story 5 - Delete Task (Priority: P3)

Users need to remove tasks that are no longer relevant.

**Why this priority**: Nice-to-have feature. Enables cleanup. P3.

**Independent Test**: Can be tested in isolation by: (1) creating multiple tasks, (2) selecting "Delete Task" with a task ID, (3) verifying the task is removed from the list and subsequent views no longer show it. Delivers task deletion capability.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** the user selects option "5" (Delete Task), **Then** the system prompts for a task ID
2. **Given** the user provides a valid task ID, **When** the system finds the task, **Then** a confirmation prompt is shown: "Are you sure? (yes/no)"
3. **Given** the user confirms deletion with "yes", **When** the task is removed from memory, **Then** the task no longer appears in the task list
4. **Given** the user enters "no" at the confirmation prompt, **When** the deletion is cancelled, **Then** the task remains in memory and the menu returns
5. **Given** the user provides an invalid task ID, **When** the system attempts to find the task, **Then** an error message is displayed and the menu returns without changes

---

### Edge Cases

- What happens when the user enters a title exceeding 200 characters? → Reject with error message; do not truncate
- What happens when the user enters a description exceeding 1000 characters? → Reject with error message; do not truncate
- What happens when the user enters an empty title (only whitespace)? → Reject with error message; require at least 1 non-whitespace character
- What happens when the task list is empty and the user tries to update/delete/mark complete? → Display error: "No tasks to modify. Create a task first."
- What happens when the user provides a task ID that doesn't exist? → Display error: "Task ID [X] not found. Please check the task list."
- What happens when the user enters invalid menu options (e.g., "A" or "7")? → Display error: "Invalid option. Please select 1-6."
- What happens when the application starts? → Display main menu immediately with no initial data loss (in-memory only, so loss is expected on exit)
- What happens if the user exits the application? → All in-memory data is lost (expected behavior for Phase I)

## Requirements

### Functional Requirements

- **FR-001**: System MUST display a main menu with options: (1) Add Task, (2) View Tasks, (3) Mark Complete/Incomplete, (4) Update Task, (5) Delete Task, (6) Exit
- **FR-002**: System MUST allow users to create a new task with a title (required, 1-200 chars) and description (optional, max 1000 chars)
- **FR-003**: System MUST assign a unique, sequential integer ID to each task upon creation
- **FR-004**: System MUST display all tasks in a consistent format: `[ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS`
- **FR-005**: System MUST toggle a task's completion status between "Not Done" and "Done"
- **FR-006**: System MUST allow users to update a task's title and/or description by task ID
- **FR-007**: System MUST allow users to delete a task by ID with a confirmation prompt
- **FR-008**: System MUST display "No tasks yet." when the task list is empty
- **FR-009**: System MUST validate all user input and reject invalid entries with clear error messages
- **FR-010**: System MUST track task creation timestamps in YYYY-MM-DD HH:MM:SS format (local timezone)
- **FR-011**: System MUST store all data in memory only; no files, databases, or persistence beyond runtime
- **FR-012**: System MUST exit gracefully when the user selects option "6" (Exit)

### Input Validation Rules

- **Title**: Required, 1-200 characters (non-whitespace), no special character restrictions
- **Description**: Optional, max 1000 characters, no special character restrictions
- **Task ID**: Integer, must exist in the current task list
- **Menu Selection**: Integer 1-6 only
- **Confirmation Prompts**: Accept "yes" or "no" (case-insensitive)

### Key Entities

- **Task**: Represents a single todo item
  - **id** (integer): Unique, sequential task identifier
  - **title** (string): Task summary, 1-200 characters
  - **description** (string): Optional task details, max 1000 characters
  - **completed** (boolean): Task status; `False` = "Not Done", `True` = "Done"
  - **created_at** (datetime): Timestamp of task creation (local timezone, YYYY-MM-DD HH:MM:SS format)

## Success Criteria

### Measurable Outcomes

- **SC-001**: A user can create a task with a title and description in fewer than 30 seconds from application start
- **SC-002**: A user can view all tasks and identify their status and creation time without ambiguity
- **SC-003**: A user can toggle a task's completion status with a single menu action and one task ID input
- **SC-004**: A user can update a task's title and/or description without losing other task data
- **SC-005**: A user can delete a task with a confirmation step that prevents accidental deletions
- **SC-006**: The application handles all invalid inputs (bad IDs, oversized text, invalid menu options) without crashing or data loss
- **SC-007**: All tasks persist in memory throughout the session and are lost on exit (expected behavior)
- **SC-008**: The application runs without external dependencies (stdlib only, Python 3.13+)

## Constitution Check

✅ **Principle I (Spec-Driven Development)**: This specification defines the feature without code. Implementation will follow approved spec.

✅ **Principle IV (Phase Governance)**: Phase I is strictly scoped: console + in-memory only. No references to persistence, web, or multi-user features.

✅ **Principle V (Technology Constraints)**: Specifies Python 3.13+, stdlib only, no external packages, console interface, in-memory storage.

✅ **Principle VI (Quality Principles)**: Specification includes all acceptance scenarios and edge cases required for comprehensive testing. Implementation must include type hints, docstrings, and test-first approach.

---

**Version**: 1.0.0 | **Created**: 2026-01-07 | **Status**: Draft → Ready for Human Approval
