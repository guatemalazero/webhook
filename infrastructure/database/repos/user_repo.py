from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import (
    select,
    update,
)
from sqlalchemy.orm import selectinload
from typing import Optional
from infrastructure.database.models import User
from domain.dtos.user import (
    UserDTO,
    UserAuthCheckDTO,
    UserWithWebhooksDTO,
)
from domain.dtos.webhook import WebhookDTO

class UsersRepo:
    def __init__(
        self,
        async_session: AsyncSession
    ):
        self._async_session = async_session

    async def create_user(self, *, login: str, password_hash: str) -> str:
        user = User(login=login, password_hash=password_hash)
        self._async_session.add(user)
        await self._async_session.flush()

        return user.id

    async def update_user(self, user_id: str, data: dict) -> None:
        statement = update(User).where(User.id == user_id).values(**data)

        await self._async_session.execute(statement)

    async def get_user(self, user_id: str) -> UserDTO:
        statement = select(User).where(User.id == user_id)

        user = await self._async_session.execute(statement)
        user = user.scalar_one_or_none()

        return UserDTO(
            login=user.login,
            password_hash=user.password_hash
        )
    
    async def get_user_by_login(self, *, login: str) -> Optional[UserAuthCheckDTO]:
        statement = select(User).where(User.login == login)

        user = await self._async_session.execute(statement)
        user = user.scalar_one_or_none()

        if user:
            return UserAuthCheckDTO(
                id=user.id,
                password_hash=user.password_hash
            )

    async def get_user_with_webhooks(self, user_id: str) -> UserWithWebhooksDTO:
        statement = (
            select(User).
            options(selectinload(User.webhooks)).
            where(User.id == user_id)
        )

        user = await self._async_session.execute(statement)
        user = user.scalar_one_or_none()

        webhooks = []
        for hook in user.webhooks: #TODO вебхуки пустые
            webhooks.append(
                WebhookDTO(
                    
                )
            )

        return UserWithWebhooksDTO(
            login=user.login,
            password_hash=user.password_hash,
            webhooks = webhooks
        )