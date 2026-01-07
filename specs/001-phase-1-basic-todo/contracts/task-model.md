# Task Model Contract

## Overview

This document specifies the contract for the Task entity in Phase I. All Task objects MUST conform to this contract.

## Type Definition

```python
@dataclass
class Task:
    """A single todo item.

    Attributes:
        id: Unique sequential identifier (int, >= 1)
        title: Task summary (str, 1-200 characters)
        description: Optional details (str, 0-1000 characters)
        completed: Completion status (bool)
        created_at: Creation timestamp (datetime, YYYY-MM-DD HH:MM:SS local)
    """
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime
```

## Field Contracts

### id: int

**Semantics**: Unique task identifier within the session.

**Constraints**:
- Type: `int`
- Range: >= 1 (always positive)
- Uniqueness: No two tasks in the same session share an ID
- Immutability: Set at creation; never changed
- Sequence: Auto-assigned in creation order (1, 2, 3, ...) without reuse

**Example**:
```python
Task(id=1, ...)  # First task created
Task(id=2, ...)  # Second task created
Task(id=5, ...)  # Fifth task (ids 3, 4 may have been deleted)
```

### title: str

**Semantics**: Human-readable summary of the task.

**Constraints**:
- Type: `str`
- Length: 1 to 200 characters (inclusive)
- Validation: Must not be empty or whitespace-only
- Allowed characters: All printable characters (no restrictions)
- Immutability: Mutable; can be updated via Update Task action
- Required: Yes (always present)

**Examples**:
```python
Task(title="Buy groceries", ...)
Task(title="Write documentation for API", ...)
Task(title="Schedule meeting @ 2pm", ...)  # Special chars allowed
```

**Invalid Examples**:
```python
Task(title="", ...)                    # Empty; invalid
Task(title="   ", ...)                 # Whitespace-only; invalid
Task(title="a" * 201, ...)            # 201 chars; exceeds 200-char limit
```

### description: str

**Semantics**: Optional detailed information about the task.

**Constraints**:
- Type: `str`
- Length: 0 to 1000 characters (inclusive)
- Validation: None required (empty string is valid)
- Allowed characters: All printable characters (no restrictions)
- Immutability: Mutable; can be updated via Update Task action
- Required: No (can be empty string)

**Examples**:
```python
Task(description="milk, eggs, bread", ...)        # Populated
Task(description="", ...)                           # Empty; valid
Task(description="Multi-line details:\n- Item 1\n- Item 2", ...)
```

**Invalid Examples**:
```python
Task(description="x" * 1001, ...)    # 1001 chars; exceeds 1000-char limit
```

### completed: bool

**Semantics**: Whether the task is finished or not.

**Constraints**:
- Type: `bool`
- Values: `True` (done) or `False` (not done)
- Default: `False` (newly created tasks are not done)
- Immutability: Mutable; toggled via Mark Complete/Incomplete action
- Required: Yes (always present)

**Examples**:
```python
Task(completed=False, ...)   # Not Done
Task(completed=True, ...)    # Done
```

**Display Mapping**:
- `completed=False` → Display as "Not Done"
- `completed=True` → Display as "Done"

### created_at: datetime

**Semantics**: When the task was created (local timezone, precise to seconds).

**Constraints**:
- Type: `datetime.datetime`
- Timezone: Local timezone (system time at creation)
- Precision: Seconds (no microseconds in display)
- Format: `YYYY-MM-DD HH:MM:SS` (when displayed)
- Immutability: Set at creation; never changed
- Required: Yes (always present)

**Examples**:
```python
Task(created_at=datetime(2026, 1, 7, 14, 30, 22), ...)
# Displays as: "2026-01-07 14:30:22"

Task(created_at=datetime.now(), ...)
# Displays as current time formatted as above
```

## Methods

### format_display() -> str

**Purpose**: Format task for display in task list.

**Signature**:
```python
def format_display(self) -> str:
    """Return formatted task for task list display.

    Returns:
        String in format: [ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
    """
```

**Output Format**:
```
[ID] Title (Status) - Created: YYYY-MM-DD HH:MM:SS
```

**Example Output**:
```
[1] Buy groceries (Not Done) - Created: 2026-01-07 14:30:22
[5] Write report (Done) - Created: 2026-01-07 15:45:10
```

**Status Values**:
- `"Not Done"` if `self.completed == False`
- `"Done"` if `self.completed == True`

**Timestamp Format**:
- Extract year, month, day, hour, minute, second from `created_at`
- Format as `YYYY-MM-DD HH:MM:SS`
- No microseconds, no timezone suffix

## Invariants

The following invariants MUST hold for all Task instances:

1. **Valid ID**: `task.id >= 1` (always)
2. **Valid Title**: `1 <= len(task.title.strip()) <= 200` (always)
3. **Valid Description**: `len(task.description) <= 1000` (always)
4. **Valid Completion**: `task.completed in (True, False)` (always)
5. **Valid Timestamp**: `task.created_at` is a valid datetime in local timezone
6. **Immutable ID**: `task.id` never changes after creation
7. **Immutable Timestamp**: `task.created_at` never changes after creation

## Comparison & Equality

Two Task objects are equal if all fields are equal:

```python
task1 = Task(id=1, title="Buy groceries", description="...", completed=False, created_at=...)
task2 = Task(id=1, title="Buy groceries", description="...", completed=False, created_at=...)
assert task1 == task2  # True if all fields match
```

**Ordering**: Tasks can be ordered by `id` (ascending).

```python
tasks = [task3, task1, task2]
sorted_tasks = sorted(tasks, key=lambda t: t.id)  # [task1, task2, task3]
```

## Serialization (Future Phases)

**Phase I**: No serialization needed (in-memory only).

**Phase II** (Persistence): Tasks MAY be serialized to JSON/storage format. The contract above ensures clean serialization:

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "milk, eggs, bread",
  "completed": false,
  "created_at": "2026-01-07T14:30:22"
}
```

---

**Version**: 1.0.0 | **Created**: 2026-01-07
