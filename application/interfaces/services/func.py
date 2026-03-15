from typing import (
    Protocol,
    Optional
)
from datetime import (
    datetime,
    timezone
)
from application.interfaces.database.uow import UnitOfWorkInterface
from domain.dtos.task import TaskDTO

class FuncInterface(Protocol):
    def get_time(self, tz: timezone) -> datetime: ...
    def create_endpoint_url(self, secret: str) -> str: ...
    async def get_task(self, task_id, uow: UnitOfWorkInterface) -> Optional[TaskDTO]: ...
    def get_first_offset(self, current_update_id: int) -> int: ...
