from typing import (
    Any,
    Protocol
)
from domain.dtos.notificator.base import NotificatorDTO
from domain.enums import NotificatorKind

class Sender(Protocol):
    async def __call__(self, meta: dict[str, Any], text: str) -> None: ...

class SendNotificationAdapter:
    def __init__(
        self,
        registry: dict[NotificatorKind, Sender]
    ):
        self._registry = registry

    async def send_notification(
        self,
        notificator_data: NotificatorDTO,
        text: str
    ):
        sender = self._registry[notificator_data.kind]

        await sender(meta=notificator_data.meta, text=text)