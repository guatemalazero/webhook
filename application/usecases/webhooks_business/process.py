from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface
from domain.exceptions.webhook_business import WebhookNotFoundError
from domain.dtos.task import TaskCreateDTO
from domain.enums import TaskKind

class ProccessWebhookUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface
    ):
        self._url_secret = url_secret_service

    async def __call__(
        self,
        uow: UnitOfWorkInterface,
        secret: str
    ) -> None:
        hashed_secret = self._url_secret.hash(secret)

        webhook = await uow.webhook.get_webhook_by_secret(hashed_secret=hashed_secret)

        if webhook is None:
            raise WebhookNotFoundError()

        notification_adress = webhook.notification_address

        dto = TaskCreateDTO(
            kind = TaskKind.PROCESS_WEBHOOK ,
            payload = ... ,
        )

        task_id = await uow.task.create_task()