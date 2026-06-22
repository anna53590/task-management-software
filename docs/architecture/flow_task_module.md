# Task Management Module Architecture

This diagram reflects the internal structure of the task management backend module based on the current implementation.

## Mermaid Diagram

```mermaid
flowchart TD
    C1[CreateTaskCommand]
    C2[ToggleTaskCommand]
    C3[DeleteTaskCommand]

    V[validate_task_input]
    B[build_task]
    R1[add_task]
    R2[toggle_task_completion]
    R3[delete_task]

    T[Task model]
    J[(tasks.json)]

    C1 --> V
    V -->|valid input| B
    V -->|invalid input| E1[Return validation error]
    B --> T
    T --> R1
    R1 --> J

    C2 --> R2
    R2 --> J

    C3 --> R3
    R3 --> J

    subgraph Command_Layer
        C1
        C2
        C3
    end

    subgraph Task_Service
        V
        B
    end

    subgraph Repository_Layer
        R1
        R2
        R3
    end
```


## Key Architectural Decision

The module uses the **Command pattern** to separate user actions into explicit operations:

- create task
- toggle completion
- delete task

Task creation uses both the service layer and the repository layer because it requires validation and task construction before persistence.

Task completion updates and task deletion go directly through repository operations because they primarily modify stored task state rather than construct new task objects.