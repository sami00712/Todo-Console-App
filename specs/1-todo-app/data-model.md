# Data Model: Todo App

## Task Entity

### Attributes
- **id**: `int` (unique identifier, auto-assigned)
- **title**: `str` (required, non-empty)
- **description**: `str` (optional, can be empty)
- **completed**: `bool` (default: False)

### Implementation Details
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

## In-Memory Storage

### Structure
- Use a Python list to store Task objects
- Use a simple integer counter for auto-incrementing IDs
- Tasks exist only during application runtime

### Example Structure
```python
tasks: List[Task] = []
next_id: int = 1
```

## Validation Rules
- Title must not be empty or None
- ID must be unique within the application
- Completed status defaults to False when creating a new task