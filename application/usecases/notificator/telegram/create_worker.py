from datetime import (
    datetime,
    timedelta
)
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.func import FuncInterface
from application.interfaces.services.telegram_service import TelegramServiceInterface
from domain.dtos.task_payload import CreateTelegramNotificatorDTO
from domain.dtos.notificator.telegram import TelegramNotificatorMetaDTO
from domain.dtos.notificator.base import CreateNotificatorDTO
from domain.enums import NotificatorKind

class CreateTelegramNotificatorUsecase:
    def __init__(
        self,
        func: FuncInterface,
        telegram_service: TelegramServiceInterface,
        timeout: int
    ):
        self._func = func
        self._telegram = telegram_service
        self._timeout = timeout

    async def __call__(
        self,
        task_id: str,
        uow: UnitOfWorkInterface
    ):
        task = await self._func.get_task(task_id=task_id, uow=uow)
        
        if task is None:
            print("Таска по несуществующему id")
            return

        payload = CreateTelegramNotificatorDTO(**task.payload)

        response = await self._telegram.get_updates(token=payload.bot_token, timeout=2, offset=0)
        if response["result"]:
            current_update_id = response["result"][-1]["update_id"]
        else:
            current_update_id=0
        offset = self._func.get_first_offset(current_update_id)

        end_time = datetime.now() + timedelta(seconds=self._timeout)
        wait_time = self._timeout



        while datetime.now() < end_time:
            response = await self._telegram.get_updates(token=payload.bot_token, timeout=wait_time, offset=offset)

            for update in response["result"]:
                if not update.get("message"):
                    continue
                if not update["message"].get("text"):
                    continue

                if update["message"]["text"] == payload.secret:
                    meta = TelegramNotificatorMetaDTO(
                        bot_token=payload.bot_token,
                        chat_id=update["message"]["chat"]["id"]
                    )
                    
                    dto = CreateNotificatorDTO(
                        user_id= payload.user_id,
                        kind = NotificatorKind.TELEGRAM,
                        meta = meta.to_dict()
                    )
                    
                    await uow.notificator.create_notificator(dto.to_dict())

                    await self._telegram.send_message(token=payload.bot_token, chat_id=update["message"]["chat"]["id"], text="✅ Бот успешно зарегистрирован")

                    return
                offset = update["update_id"] + 1

            wait_time = int((end_time - datetime.now()).total_seconds())
        