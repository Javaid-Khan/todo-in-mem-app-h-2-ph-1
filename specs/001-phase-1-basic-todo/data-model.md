# Phase I Data Model

## Entity: Task

### Definition

A Task represents a single todo item that a user wants to track. Tasks have immutable identity (ID and creation timestamp) and mutable state (title, description, completion status).

### Fields

| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| `id` | `int` | Yes | Unique, sequential, auto-assigned | Unique task identifier; assigned in creation order |
| `title` | `str` | Yes | 1-200 characters, non-empty | Task summary; primary display field |
| `description` | `str` | No | Max 1000 characters | Optional task details; may be empty string |
| `completed` | `bool` | Yes | N/A | Task status: `False` = "Not Done", `True` = "Done" |
| `created_at` | `datetime` | Yes | Immutable | Task creation timestamp (local timezone) |

### State Machine

```
Task Creation
    ↓
[completed = False]
    ↓
User Toggle ←→ [completed = True]
    ↓
(can update title/description at any state)
    ↓
User Delete
    ↓
Task removed from memory
```

### Immutable Fields

- **id**: Auto-assigned on creation; never changes
- **created_at**: Set at creation time; never changes

### Mutable Fields

- **title**: Can be updated via "Update Task" menu option
- **description**: Can be updated via "Update Task" menu option
- **completed**: Can be toggled via "Mark Complete/Incomplete" menu option

### Display Format

Task display format (used in "View Tasks" list):

```
[ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
```

Example:
```
[1] Buy groceries (Not Done) - Created: 2026-01-07 14:30:22
[2] Write report (Done) - Created: 2026-01-07 15:45:10
```

Status values:
- `"Not Done"` when `completed == False`
- `"Done"` when `completed == True`

### Validation Rules

#### Title
- Required (cannot be empty or whitespace-only)
- Minimum 1 character (non-whitespace)
- Maximum 200 characters
- No special character restrictions
- Applied on: Create, Update

#### Description
- Optional (can be empty string)
- Maximum 1000 characters
- No special character restrictions
- Applied on: Create, Update

#### ID
- Auto-assigned integer starting from 1
- Incremented by 1 for each new task
- Never reused (even after deletion)
- Example sequence: 1, 2, 3, ... (never 1, 2, 1 after deletion of 3)

#### Completion Status
- Boolean only: `True` or `False`
- Toggled via "Mark Complete/Incomplete" action
- Initial value: `False` (newly created tasks start as "Not Done")

#### Creation Timestamp
- Set automatically at task creation time
- Format: `YYYY-MM-DD HH:MM:SS` (local timezone)
- Example: `2026-01-07 14:30:22`
- Immutable (never updated)

## Storage Model

### In-Memory Dictionary

```python
tasks: dict[int, Task] = {
    1: Task(id=1, title="Buy groceries", description="milk, eggs, bread",
            completed=False, created_at=datetime(...)),
    2: Task(id=2, title="Write report", description="Q4 summary",
            completed=True, created_at=datetime(...)),
    5: Task(id=5, title="Call mom", description="",
            completed=False, created_at=datetime(...)),
}
```

**Storage Notes:**
- Key: task ID (int)
- Value: Task object (dataclass)
- ID sequence is NOT necessarily contiguous (e.g., if task 3 and 4 are deleted, the dict still has 1, 2, 5)
- Order: retrieved via `get_all_tasks()` which sorts by ID
- Persistence: None; data is lost on application exit

## Operations

### Create Task

**Input**: title (str), description (str, optional)

**Process**:
1. Validate title (1-200 chars)
2. Validate description (max 1000 chars)
3. Create Task with auto-incremented ID
4. Assign `created_at` to current datetime
5. Set `completed = False`
6. Store in dictionary

**Output**: Task object

**Validation Errors**:
- Title empty/whitespace → "Title cannot be empty."
- Title > 200 chars → "Title must be 200 characters or less."
- Description > 1000 chars → "Description must be 1000 characters or less."

### Read Task

**Input**: task_id (int)

**Process**:
1. Look up task in dictionary by ID
2. Return Task object or None

**Output**: Task object or None

### Read All Tasks

**Input**: None

**Process**:
1. Retrieve all Task objects from dictionary
2. Sort by ID ascending
3. Return list

**Output**: List[Task]

### Update Task

**Input**: task_id (int), title (str, optional), description (str, optional)

**Process**:
1. Look up task by ID
2. If not found, return None
3. If title provided: validate and update
4. If description provided: validate and update
5. Return updated Task

**Output**: Task object or None

**Validation Errors**:
- Same as Create Task (title and description)

### Delete Task

**Input**: task_id (int)

**Process**:
1. Look up task by ID
2. If not found, return False
3. Remove from dictionary
4. Return True

**Output**: bool (success/failure)

### Toggle Completion

**Input**: task_id (int)

**Process**:
1. Look up task by ID
2. If not found, return None
3. Flip `completed` boolean
4. Return updated Task

**Output**: Task object or None

## Relationships

In Phase I, tasks are isolated; no relationships between tasks.

**Future Phases** (out of scope):
- Phase II might add parent/subtask relationships
- Phase IV might add task assignments/ownership
- Phase V might add task tagging/categories

---

**Version**: 1.0.0 | **Created**: 2026-01-07
