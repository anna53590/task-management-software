from dataclasses import asdict
from typing import Any, Dict

from app.task_management.command import Command
from app.task_management.task_repository import add_task
from app.task_management.task_service import build_task, validate_task_input


class CreateTaskCommand(Command):
    def __init__(self, task_input: Dict[str, Any]) -> None:
        self._task_input = task_input

    def execute(self) -> Dict[str, Any]:
        validation = validate_task_input(self._task_input)

        if not validation["success"]:
            return {
                "success": False,
                "task": None,
                "tasks": None,
                "error": validation["error"]
            }

        task = build_task(self._task_input)
        task_dict = asdict(task)
        updated_tasks = add_task(task_dict)

        return {
            "success": True,
            "task": task_dict,
            "tasks": updated_tasks,
            "error": None
        }