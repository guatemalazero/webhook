from dataclasses import dataclass
from typing import Any
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class CreateTelegramNotificatorDTO(BaseDataclass):
    user_id: str
    bot_token: str
    secret: str

@dataclass(frozen=True)
class ProcessWebhookDTO(BaseDataclass):
    notificator_pk: str
    webhook_data_pk: str