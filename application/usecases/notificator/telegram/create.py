from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.url_secret_service import UrlSecretServiceInterface
from application.interfaces.services.telegram_service import TelegramServiceInterface
from application.interfaces.services.enqueue_service import EnqueueServiceInterface
from domain.dtos.notificator.telegram import CreateTelegramDTO
from domain.dtos.task import TaskCreateDTO
from domain.dtos.task_payload import CreateTelegramNotificatorDTO
from domain.dtos.usecase import CreateTelegramNotificatorUsecaseReturnDTO
from domain.exceptions.telegram_exception import InvalidToken
from domain.enums import TaskKind

class CreateTelegramNotificatorUsecase:
    def __init__(
        self,
        url_secret_service: UrlSecretServiceInterface,
        telegram_service: TelegramServiceInterface,
        enqueue_service: EnqueueServiceInterface
    ):
        self._url_secret = url_secret_service
        self._telegram = telegram_service
        self._enqueue_service = enqueue_service

    async def __call__(
        self,
        user_id: str ,
        data: CreateTelegramDTO ,
        uow: UnitOfWorkInterface
    ):
        
        ping = await self._telegram.ping(token = data.bot_token)

        if ping is False:
            raise InvalidToken()

        secret = self._url_secret.create()

        kind = TaskKind.CREATE_TELEGRAM_NOTIFICATOR

        payload = CreateTelegramNotificatorDTO(
            user_id= user_id ,
            bot_token=data.bot_token,
            secret=secret,
        ).to_dict()

        dto = TaskCreateDTO(
            kind = kind ,
            payload = payload
        )

        task_id = await uow.task.create_task(dto.to_dict())
        await uow.commit()

        await self._enqueue_service.enqueue(task_id=task_id, task_kind=kind)

        return CreateTelegramNotificatorUsecaseReturnDTO(
            secret = secret
        )