from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import (
    Any,
    Optional
)
from infrastructure.database.models import Notificator
from domain.dtos.notificator.base import NotificatorDTO

class NotificatorRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_notificator(self, data: dict[str, Any]) -> str:
        notificator = Notificator(**data)

        self._async_session.add(notificator)
        await self._async_session.flush()

        return notificator.id
    
    async def get_notificator(self, filters: dict[str, Any]) -> Optional[NotificatorDTO]:
        statement = select(Notificator).filter_by(**filters)

        st_result = await self._async_session.execute(statement)
        st_result = st_result.scalar_one_or_none()

        if st_result is None:
            return None
        
        return NotificatorDTO(
            id = st_result.id,
            user_id = st_result.user_id,
            kind=st_result.kind,
            meta=st_result.meta
        )