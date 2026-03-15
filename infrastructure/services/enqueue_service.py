from typing import Any
from domain.enums import TaskKind
from infrastructure.worker.tasks.webhook import *
from application.interfaces.task import DecoratedTask

class EnqueueService:
    def __init__(
        self,
        registry: dict[TaskKind, DecoratedTask[Any]]
    ):
        self._registry = registry

    async def enqueue(self, task_id: str, task_kind: TaskKind) -> None:
        task = self._registry[task_kind]

        await task.kiq(task_id=task_id)
