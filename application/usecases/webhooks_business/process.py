from typing import Any
import json
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface
from application.interfaces.services.enqueue_service import EnqueueServiceInterface
from domain.exceptions.webhook_business_exceptions import (
    WebhookNotFoundError,
    RequiredJSON
)
from domain.dtos.task import TaskCreateDTO
from domain.dtos.task_payload import ProcessWebhookDTO
from domain.dtos.webhook_data import CreateWebhookDataDTO
from domain.dtos.webhook import WebhookFilterDTO
from domain.enums import TaskKind

class ProcessWebhookUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface,
        enqueue_service: EnqueueServiceInterface
    ):
        self._url_secret = url_secret_service
        self._enqueue = enqueue_service

    async def __call__(
        self,
        raw_body: bytes ,
        headers: dict[str, Any],
        uow: UnitOfWorkInterface,
        secret: str
    ) -> None:
        hashed_secret = self._url_secret.hash(secret)
        filter = WebhookFilterDTO(
            secret_hashed=hashed_secret
        )
        webhook = await uow.webhook.get_webhook(filter.filter_to_dict())

        if webhook is None:
            raise WebhookNotFoundError()

        try:
            parsed_body = json.loads(raw_body.decode())
        except:
            raise RequiredJSON()

        dto = CreateWebhookDataDTO(
            headers=headers,
            raw_body=raw_body,
            parsed_body=parsed_body
        )

        webhook_data_pk = await uow.webhook_data.create_webhook_data(dto.to_dict())

        kind = TaskKind.PROCESS_WEBHOOK

        payload = ProcessWebhookDTO(
            notificator_pk=webhook.notification_id,
            webhook_data_pk=webhook_data_pk
        ).to_dict()

        dto = TaskCreateDTO(
            kind = kind ,
            payload = payload ,
        )

        task_id = await uow.task.create_task(dto.to_dict())
        await uow.commit()
        
        await self._enqueue.enqueue(task_id=task_id, task_kind=kind)