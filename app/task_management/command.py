from abc import ABC, abstractmethod
from typing import Any, Dict


class Command(ABC):
    @abstractmethod
    def execute(self) -> Dict[str, Any]:
        """Execute the command and return a structured result."""
        pass