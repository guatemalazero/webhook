from typing import Protocol
from domain.enums import TaskKind

class EnqueueServiceInterface(Protocol):
    async def enqueue(self, task_id: str, task_kind: TaskKind) -> None: ...
