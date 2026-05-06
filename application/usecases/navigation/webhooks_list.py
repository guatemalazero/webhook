from application.interfaces.database.uow import UnitOfWorkInterface
from domain.dtos.webhook import (
    WebhookDTO,
    WebhookFilterDTO
)

class WebhooksListUsecase:
    def __init__(
        self,
    ):
        pass

    async def __call__(
        self,
        user_id: str,
        uow: UnitOfWorkInterface
    ) -> list[WebhookDTO]:
        filters = WebhookFilterDTO(user_id=user_id)
        result = await uow.webhook.get_webhooks(filters.filter_to_dict())

        return result 
    