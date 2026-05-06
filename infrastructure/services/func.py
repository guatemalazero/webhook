import secrets
import asyncio
from typing import (
    Optional,
    Any,
    Literal
)
from datetime import (
    datetime,
    timezone
)
from domain.dtos.task import TaskDTO
from domain.dtos.webhook import WebhookDTO
from application.interfaces.database.uow import UnitOfWorkInterface

class Func:
    def __init__(
        self,
        delay: int
    ):
        self._delay = delay

    def create_pk(self, width: int = 20) -> str:
        pk = secrets.token_hex(width//4)

        return pk
    
    def get_time(self, tz: timezone):
        return datetime.now(tz)
    
    def create_endpoint_url(self, secret: str):
        return f"http://localhost:8000/webhookbusiness/process/{secret}"
    
    async def get_task(self, task_id, uow: UnitOfWorkInterface) -> Optional[TaskDTO]:
        task = None
        for _ in range(3):
            task = await uow.task.get_task(task_id)
            if task is not None:
                break

            await asyncio.sleep(self._delay)

        return task
    
    def get_first_offset(self, current_update_id: int) -> int:
        if current_update_id < 10:
            return 0
        else:
            return current_update_id - 10