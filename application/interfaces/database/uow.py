from typing import Protocol
from application.interfaces.database.repos.refresh_token_repo import RefreshTokenRepoInterface
from application.interfaces.database.repos.user_repo import UsersRepoInterface
from application.interfaces.database.repos.webhook_repo import WebhookRepoInterface
from application.interfaces.database.repos.task_repo import TaskRepoInterface
from application.interfaces.database.repos.webhook_data_repo import WebhookDataRepoInterface
from application.interfaces.database.repos.notification_repo import NotificatorRepoInterface

class UnitOfWorkInterface(Protocol):
    user: UsersRepoInterface
    webhook: WebhookRepoInterface
    webhook_data: WebhookDataRepoInterface
    token: RefreshTokenRepoInterface
    task: TaskRepoInterface
    notificator: NotificatorRepoInterface

    async def commit(self) -> None: ... 