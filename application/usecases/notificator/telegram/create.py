from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface
from domain.dtos.notificator.telegram import CreateTelegramDTO
from domain.dtos.task import TaskCreateDTO
from domain.dtos.task_payload import CreateTelegramNotificatorDTO
from domain.dtos.usecase import CreateTelegramNotificatorUsecaseReturnDTO
from domain.enums import TaskKind

class CreateTelegramNotificatorUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface
    ):
        self._url_secret = url_secret_service

    async def __call__(
        self,
        data: CreateTelegramDTO ,
        uow: UnitOfWorkInterface
    ):
        
        # Логика проверки токена на его валидность #

        secret = self._url_secret.create()

        payload = CreateTelegramNotificatorDTO(
            bot_token=data.bot_token,
            secret=secret
        ).to_dict()

        dto = TaskCreateDTO(
            kind = TaskKind.CREATE_TELEGRAM_NOTIFICATOR ,
            payload = payload
        )

        task_id = await uow.task.create_task(dto.to_dict())

        # Логика отправки таски в редис #

        return CreateTelegramNotificatorUsecaseReturnDTO(
            secret = secret
        )