from typing import Any, Dict
from uuid import uuid4

from app.models.task import Task


MAX_TITLE_LENGTH = 100


def validate_task_input(task_input: Dict[str, Any]) -> Dict[str, Any]:
    raw_title = task_input.get("title", "")
    title = raw_title.strip() if isinstance(raw_title, str) else ""

    due_date = task_input.get("due_date")

    if not title:
        return {
            "success": False,
            "error": "Task name is required."
        }

    if len(title) > MAX_TITLE_LENGTH:
        return {
            "success": False,
            "error": f"Task name must be {MAX_TITLE_LENGTH} characters or fewer."
        }

    if not due_date:
        return {
            "success": False,
            "error": "Due date is required."
        }

    return {
        "success": True,
        "error": None
    }


def build_task(task_input: Dict[str, Any]) -> Task:
    title = task_input["title"].strip()
    due_date = str(task_input["due_date"])

    return Task(
        id=str(uuid4()),
        title=title,
        due_date=due_date,
        completed=False
    )