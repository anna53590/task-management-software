# Task Creation Flow

The following flowchart describes the logic of the **task creation** feature. It reflects the validation rules and task object construction defined in the feature requirements.

```mermaid
flowchart TD
    A[User submits task name and due date] --> B[Validate task name]
    B --> C{Is task name present after trimming whitespace?}

    C -- No --> D[Return error: task name is required]
    C -- Yes --> E{Is task name 100 characters or fewer?}

    E -- No --> F[Return error: task name exceeds max length]
    E -- Yes --> G{Is due date provided?}

    G -- No --> H[Return error: due date is required]
    G -- Yes --> I[Create new task object]

    I --> J[Generate task id]
    J --> K[Set completed = false]
    K --> L[Return success result with created task]
```


