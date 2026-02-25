from dataclasses import dataclass
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class CreateTelegramNotificatorDTO(BaseDataclass):
    bot_token: str
    secret: str

@dataclass(frozen=True)
class ProcessWebhookDTO(BaseDataclass):
    notificator_pk: str
    