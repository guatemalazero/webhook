from domain.dtos.webhook import WebhookCreateDTO
from domain.dtos.usecase import CreateWebhookUsecaseReturnDTO
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface
from application.interfaces.services.func import FuncInterface

class CreateWebhookUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface,
        func: FuncInterface
    ):
        self._url_secret = url_secret_service
        self._func = func

    async def __call__(
        self,
        user_id: str,
        data: WebhookCreateDTO,
        uow: UnitOfWorkInterface
    ) -> CreateWebhookUsecaseReturnDTO:
        dictionary = data.to_dict()
        dictionary["user_id"] = user_id

        secret = self._url_secret.create()
        hashed_secret = self._url_secret.hash(secret)
        dictionary["secret_hashed"] = hashed_secret

        webhook_id = await uow.webhook.create_webhook(dictionary)

        endpoint_url = self._func.create_endpoint_url(secret)

        return CreateWebhookUsecaseReturnDTO(
            webhook_id=webhook_id,
            endpoint_url= endpoint_url
        )