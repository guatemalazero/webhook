from typing import (
    Protocol,
    Any,
    Optional
)
from domain.dtos.webhook_data import WebhookDataDTO

class WebhookDataRepoInterface(Protocol):
    async def create_webhook_data(self, data: dict[str, Any]) -> str: ...
    async def get_webhook_data(self, filters: dict[str, Any]) -> Optional[WebhookDataDTO] : ...