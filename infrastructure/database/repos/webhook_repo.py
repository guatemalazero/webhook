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
from domain.dtos.webhook import (
    WebhookDTO,
    WebhookChechDTO
)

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
    
    async def get_webhooks(self, user_id: str) -> list[WebhookDTO]:
        statement = select(Webhook).where(Webhook.user_id == user_id)

        st_result = await self._async_session.execute(statement)
        st_result = st_result.scalars()
        result: list[WebhookDTO] = []
        for webhook in st_result:
            result.append(
                WebhookDTO(
                    id = webhook.id,
                    user_id=webhook.user_id,
                    name = webhook.name,
                    secret=webhook.secret,
                    notificator_address=webhook.notification_address
                )
            )

        return result
    
    async def get_webhook_by_secret(self, *, hashed_secret: str) -> Optional[WebhookChechDTO]:
        statement = select(Webhook).where(Webhook.secret == hashed_secret)

        st_result = await self._async_session.execute(statement)
        webhook = st_result.scalar_one_or_none()

        if webhook is None:
            return None
        
        return WebhookChechDTO(
            id = webhook.id,
            user_id = webhook.user_id,
            name = webhook.name,
            notification_address=webhook.notification_address
        )