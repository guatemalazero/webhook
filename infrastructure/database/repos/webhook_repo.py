from typing import (
    Any,Optional
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import (
    select,
    update,
    delete
)
from infrastructure.database.models import Webhook
from domain.dtos.webhook import WebhookDTO

class WebhookRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_webhook(self, data: dict[str, Any]) -> str:
        webhook = Webhook(**data)

        self._async_session.add(webhook)
        await self._async_session.flush()

        return webhook.id
    
    async def update_webhook(self, id: str, user_id: str, data: dict[str, Any]) -> Optional[str]:
        statement = update(Webhook).where(
            Webhook.id == id,
            Webhook.user_id == user_id,
        ).values(**data).returning(Webhook.id)

        result = await self._async_session.execute(statement)
        return result.scalar_one_or_none()

    async def delete_webhook(self, id: str, user_id: str) -> Optional[str]:
        statement = delete(Webhook).where(
            Webhook.user_id == user_id,
            Webhook.id == id
        ).returning(Webhook.id)

        result =   await self._async_session.execute(statement)
        return result.scalar_one_or_none()

    async def get_webhook(self, filters: dict[str, Any]) -> Optional[WebhookDTO]:
        statement = select(Webhook).filter_by(**filters)

        st_result = await self._async_session.execute(statement)
        st_result = st_result.scalar_one_or_none()

        if st_result is None:
            return None
        
        return WebhookDTO(
            id=st_result.id,
            user_id=st_result.user_id,
            name=st_result.name,
            secret_hashed=st_result.secret_hashed,
            notification_id=st_result.notification_id
        )
        
    
    async def get_webhooks(self, filters: dict[str, Any]) -> Optional[list[WebhookDTO]]:
        statement = select(Webhook).filter_by(**filters)

        st_result = await self._async_session.execute(statement)
        st_result = st_result.scalars()
        
        if st_result is None:
            return None
        
        result: list[WebhookDTO] = []
        for webhook in st_result:
            result.append(
                WebhookDTO(
                    id = webhook.id,
                    user_id=webhook.user_id,
                    name = webhook.name,
                    secret_hashed=webhook.secret_hashed,
                    notification_id=webhook.notification_address
                )
            )

        return result