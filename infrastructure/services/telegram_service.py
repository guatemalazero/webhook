from httpx import AsyncClient
from typing import (
    Any,
    Optional
)
from datetime import (
    timedelta,
    datetime
)
from domain.enums import TelegramOperation

OPERATIONS_REGISTER = {
    TelegramOperation.PING: "/getMe",
    TelegramOperation.SEND_MESSAGE: "/sendMessage",
    TelegramOperation.GET_UPDATES: "/getUpdates"
}

class TelegramService:
    def __init__(
        self,
        http_client: AsyncClient
    ):
        self._http = http_client

    async def ping(self, token: str) -> bool:
        endpoint_url = self._operation_endpoint(operation=TelegramOperation.PING, token=token)

        response = await self._http.get(endpoint_url)
        response.raise_for_status()

        data = response.json()    

        return data["ok"]

    async def get_updates(self, token: str, timeout: int, offset: int) -> dict[str, Any]:
        endpoint_url = self._operation_endpoint(operation=TelegramOperation.GET_UPDATES, token=token)

        response = await self._http.get(
            url=endpoint_url,
            params={
                "timeout": timeout,
                "offset": offset
            }
        )
        response.raise_for_status()

        return response.json()
    
    async def send_message(self, token: str, chat_id: str, text: str) -> None:
        endpoint_url = self._operation_endpoint(operation=TelegramOperation.SEND_MESSAGE, token=token)

        await self._http.post(
            url=endpoint_url,
            params={
                "chat_id": chat_id,
                "text": text
            }
        )

    def _operation_endpoint(self, operation: TelegramOperation, token: str):
        return f"/bot{token}" + OPERATIONS_REGISTER[operation]