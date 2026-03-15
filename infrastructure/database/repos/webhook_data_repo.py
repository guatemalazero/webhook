from typing import (
    Any,
    Optional
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from infrastructure.database.models import WebhookData
from domain.dtos.webhook_data import WebhookDataDTO

class WebhookDataRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_webhook_data(self, data: dict[str, Any]) -> str:
        webhook_data = WebhookData(**data)

        self._async_session.add(webhook_data)
        await self._async_session.flush()

        return webhook_data.id
    
    async def get_webhook_data(self, filters: dict[str, Any]) -> Optional[WebhookDataDTO] :
        statement = select(WebhookData).filter_by(**filters)

        st_result = await self._async_session.execute(statement)
        st_result = st_result.scalar_one_or_none()

        if st_result is None:
            return None
        
        return WebhookDataDTO(
            id=st_result.id,
            headers=st_result.headers,
            raw_body=st_result.raw_body,
            parsed_body=st_result.parsed_body
        )