from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    due_date: str
    completed: bool = False