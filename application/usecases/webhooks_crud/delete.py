from application.interfaces.database.uow import UnitOfWorkInterface
from domain.exceptions.webhook_crud_exceptions import WebhookNotFoundError

class DeleteWebhookUsecase:
    def __init__(
        self
    ):
        pass

    async def __call__(
        self,
        id: str,
        user_id: str,
        uow: UnitOfWorkInterface
    ):
        webhook_id = await uow.webhook.delete_webhook(id=id, user_id=user_id)
        print(webhook_id)
        if webhook_id is None:
            raise WebhookNotFoundError()