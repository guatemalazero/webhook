import json
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.func import FuncInterface
from application.usecases.send.adapter import SendNotificationAdapter
from domain.dtos.task_payload import ProcessWebhookDTO
from domain.dtos.webhook_data import WebhookDataFilterDTO
from domain.dtos.notificator.base import NotificatorFilterDTO

class ProcessWebhookUsecase:
    def __init__(
        self,
        func: FuncInterface,
        send_notification_adapter: SendNotificationAdapter
    ):
        self._func = func
        self._adapter = send_notification_adapter

    async def __call__(
        self,
        task_id: str,
        uow: UnitOfWorkInterface ,
    ):
        task = await self._func.get_task(task_id=task_id, uow=uow)

        if task is None:
            print("Таска по несуществующему id")
            return
        
        payload = ProcessWebhookDTO(**task.payload)

        webhook_data_filter = WebhookDataFilterDTO(
            id=payload.webhook_data_pk
        )
        webhook_data = await uow.webhook_data.get_webhook_data(webhook_data_filter.filter_to_dict())
        if webhook_data is None:
            raise ValueError("WebhookData не найден по полученному pk")
        
        notificator_filter_dto = NotificatorFilterDTO(
            id=payload.notificator_pk
        )
        notificator_data = await uow.notificator.get_notificator(notificator_filter_dto.filter_to_dict())
        if notificator_data is None:
            raise ValueError("NotificatorData не найден по полученному pk")
        
        text = json.dumps(webhook_data.parsed_body)
        await self._adapter.send_notification(notificator_data=notificator_data, text=text)
        
