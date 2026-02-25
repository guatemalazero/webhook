from typing import (
    Optional,
    Any
)
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from infrastructure.database.models import Task
from domain.dtos.task import TaskDTO

class TaskRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_task(self, data: dict[str, Any]) -> str:
        task = Task(**data)

        self._async_session.add(task)
        await self._async_session.flush()

        return task.id
    
    async def get_task(self, id: str) -> Optional[TaskDTO] :
        statement = select(Task).where(Task.id == id)

        st_res = await self._async_session.execute(statement)
        task = st_res.scalar_one_or_none()

        if task is None:
            return None
        
        return TaskDTO(
            id = task.id,
            status = task.status,
            kind = task.kind,
            payload=task.payload
        )