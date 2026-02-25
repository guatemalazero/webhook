from typing import Protocol
from application.interfaces.database.repos.refresh_token_repo import RefreshTokenRepoInterface
from application.interfaces.database.repos.user_repo import UsersRepoInterface
from application.interfaces.database.repos.webhook_repo import WebhookRepoInterface
from application.interfaces.database.repos.task_repo import TaskRepoInterface

class UnitOfWorkInterface(Protocol):
    user: UsersRepoInterface
    webhook: WebhookRepoInterface
    token: RefreshTokenRepoInterface
    task: TaskRepoInterface

    async def commit(self) -> None: ... 