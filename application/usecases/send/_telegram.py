from typing import Any
from application.interfaces.services.telegram_service import TelegramServiceInterface
from domain.dtos.notificator.telegram import TelegramNotificatorMetaDTO

class SendTelegramNotificationUsecase:
    def __init__(
        self,
        telegram_service: TelegramServiceInterface
    ):
        self._telegram = telegram_service

    async def __call__(
        self,
        meta: dict[str, Any],
        text: str
    ):
        data = TelegramNotificatorMetaDTO(**meta)

        await self._telegram.send_message(token=data.bot_token, chat_id=data.chat_id, text=text)
