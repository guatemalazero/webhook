from application.interfaces.database.uow import UnitOfWorkInterface
from domain.dtos.webhook import WebhookUpdateDTO
from domain.exceptions.webhook_crud_exceptions import WebhookNotFoundError

class UpdateWebhookUsecase:
    def __init__(
        self
    ):
        pass

    async def __call__(
        self,
        id: str,
        user_id: str,
        data: WebhookUpdateDTO,
        uow: UnitOfWorkInterface,
    ) -> None:
        webhook_id = await uow.webhook.update_webhook(id=id, user_id= user_id,data=data.to_dict())

        if webhook_id is None:
            raise WebhookNotFoundError()