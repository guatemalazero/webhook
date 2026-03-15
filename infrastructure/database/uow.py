import logging
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession
from infrastructure.database.repos.user_repo import UsersRepo
from infrastructure.database.repos.refresh_token_repo import RefreshTokenRepo
from infrastructure.database.repos.webhook_repo import WebhookRepo
from infrastructure.database.repos.notificator_repo import NotificatorRepo
from infrastructure.database.repos.task_repo import TaskRepo
from infrastructure.database.repos.webhook_data_repo import WebhookDataRepo

logger = logging.getLogger(__name__)

class UnitOfWork:
    def __init__(
        self,
        uow_factory: async_sessionmaker[AsyncSession]
    ):
        self._uow_factory = uow_factory

        self._async_session = None
        self.user = None
        self.webhook = None
        self.webhook_data = None
        self.token = None
        self.task = None
        self.notificator = None

    async def __aenter__(self):
        self._async_session = self._uow_factory()

        self.user = UsersRepo(self._async_session)
        self.webhook = WebhookRepo(self._async_session)
        self.webhook_data = WebhookDataRepo(self._async_session)
        self.token = RefreshTokenRepo(self._async_session)
        self.task = TaskRepo(self._async_session)
        self.notificator = NotificatorRepo(self._async_session)

        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        try:
            if exc_type:
                await self._async_session.rollback()
                logger.info("!WARNING! uow transaction was ended with rollback")
        finally:
            await self._async_session.close()

    async def commit(self):
        await self._async_session.commit()
