from application.interfaces.database.uow import UnitOfWorkInterface
from domain.dtos.webhook import WebhookDTO

class WebhooksListUsecase:
    def __init__(
        self
    ):
        pass

    async def __call__(
        self,
        user_id: str,
        uow: UnitOfWorkInterface
    ) -> list[WebhookDTO]:
        result = await uow.webhook.get_webhooks(user_id)

        return result
    