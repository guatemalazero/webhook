from typing import (
    Protocol,
    Any,
    Optional
)
from domain.dtos.task import TaskDTO

class TaskRepoInterface(Protocol):
    async def create_task(self, data: dict[str, Any]) -> str: ...
    async def get_task(self, id: str) -> Optional[TaskDTO] : ...
