from typing import Annotated
from taskiq_redis import RedisStreamBroker
from taskiq import TaskiqDepends
from application.interfaces.database.uow import UnitOfWorkInterface
from application.usecases.notificator.telegram.create_worker import CreateTelegramNotificatorUsecase
from application.usecases.webhooks_business.process_worker import ProcessWebhookUsecase
from application.usecases.send.adapter import SendNotificationAdapter
from application.usecases.send._telegram import SendTelegramNotificationUsecase
from domain.enums import NotificatorKind
from dependencies.base import (
    get_uow,
    telegram_service,
    func
)

# Остальные зависимости #
create_notificator_timeout = 120

broker = RedisStreamBroker(
    url="redis://localhost:6379"
)

# SendNotification блок#
send_telegram_notification_usecase = SendTelegramNotificationUsecase(
    telegram_service=telegram_service
)
adapter_registry = {
    NotificatorKind.TELEGRAM: send_telegram_notification_usecase
}
adapter = SendNotificationAdapter(
    registry=adapter_registry
)

# Usecase зависимости #
create_telegram_notificator_usecase = CreateTelegramNotificatorUsecase(
    func = func ,
    telegram_service= telegram_service ,
    timeout= create_notificator_timeout ,
)
process_webhook_usecase = ProcessWebhookUsecase(
    func=func,
    send_notification_adapter=adapter
)

# Функции #
def get_create_telegram_notificator_usecase() -> CreateTelegramNotificatorUsecase:
    return create_telegram_notificator_usecase

def get_process_webhook_usecase() -> ProcessWebhookUsecase:
    return process_webhook_usecase

# Annotated #
uow = Annotated[UnitOfWorkInterface, TaskiqDepends(get_uow)]
create_telegram_notificator = Annotated[CreateTelegramNotificatorUsecase, TaskiqDepends(get_create_telegram_notificator_usecase)]
process_webhook = Annotated[ProcessWebhookUsecase, TaskiqDepends(get_process_webhook_usecase)]