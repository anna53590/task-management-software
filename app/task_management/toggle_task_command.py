from typing import Any, Dict

from app.task_management.command import Command
from app.task_management.task_repository import toggle_task_completion


class ToggleTaskCommand(Command):
    def __init__(self, task_id: str, completed: bool) -> None:
        self._task_id = task_id
        self._completed = completed

    def execute(self) -> Dict[str, Any]:
        updated_tasks = toggle_task_completion(self._task_id, self._completed)

        return {
            "success": True,
            "tasks": updated_tasks,
            "error": None
        }