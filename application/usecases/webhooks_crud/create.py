from domain.dtos.webhook import WebhookCreateDTO
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface

class CreateWebhookUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface
    ):
        self._url_secret = url_secret_service

    async def __call__(
        self,
        user_id: str,
        data: WebhookCreateDTO,
        uow: UnitOfWorkInterface
    ) -> str:
        dictionary = data.to_dict()
        dictionary["user_id"] = user_id

        secret = self._url_secret.create()
        dictionary["secret"] = secret

        webhook_id = await uow.webhook.create_webhook(dictionary)

        return webhook_id