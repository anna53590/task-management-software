from typing import Any, Dict

from app.task_management.command import Command
from app.task_management.task_repository import delete_task


class DeleteTaskCommand(Command):
    def __init__(self, task_id: str) -> None:
        self._task_id = task_id

    def execute(self) -> Dict[str, Any]:
        updated_tasks = delete_task(self._task_id)

        return {
            "success": True,
            "tasks": updated_tasks,
            "error": None
        }