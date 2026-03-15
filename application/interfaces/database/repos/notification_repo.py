from typing import (
    Protocol,
    Any,
    Optional
)
from domain.dtos.notificator.base import NotificatorDTO

class NotificatorRepoInterface(Protocol):
    async def create_notificator(self, data: dict[str, Any]) -> str: ...
    async def get_notificator(self, filters: dict[str, Any]) -> Optional[NotificatorDTO]: ...