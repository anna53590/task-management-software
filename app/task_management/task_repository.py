import json
from pathlib import Path
from typing import Any, Dict, List


TASKS_FILE = Path("tasks.json")


def ensure_tasks_file() -> None:
    if not TASKS_FILE.exists():
        TASKS_FILE.write_text("[]", encoding="utf-8")


def load_tasks() -> List[Dict[str, Any]]:
    ensure_tasks_file()

    try:
        with TASKS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)


def add_task(task: Dict[str, Any]) -> List[Dict[str, Any]]:
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    return tasks


def toggle_task_completion(task_id: str, completed: bool) -> List[Dict[str, Any]]:
    tasks = load_tasks()

    updated_tasks = []
    for task in tasks:
        if task["id"] == task_id:
            updated_task = {**task, "completed": completed}
            updated_tasks.append(updated_task)
        else:
            updated_tasks.append(task)

    save_tasks(updated_tasks)
    return updated_tasks


def delete_task(task_id: str) -> List[Dict[str, Any]]:
    tasks = load_tasks()
    updated_tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(updated_tasks)
    return updated_tasks