from dataclasses import dataclass
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class CreateTelegramDTO(BaseDataclass):
    bot_token: str

@dataclass(frozen=True)
class TelegramNotificatorMetaDTO(BaseDataclass):
    bot_token: str
    chat_id: str