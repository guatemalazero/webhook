from dependencies.taskiq import (
    broker,
    uow,
    create_telegram_notificator,
    process_webhook
)

@broker.task
async def create_notificator_telegram(
    task_id: str, 
    uow: uow,
    create_telegram_notificator: create_telegram_notificator
):
    await create_telegram_notificator(task_id=task_id, uow=uow)

    await uow.commit()

@broker.task
async def webhook_process(
    task_id: str,
    uow: uow,
    send_notification: process_webhook
):
    await send_notification(task_id=task_id, uow=uow)