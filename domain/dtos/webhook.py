from dataclasses import dataclass
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class WebhookCreateDTO(BaseDataclass):
    name: str
    secret: str
    notification_address: str

@dataclass(frozen=True)
class WebhookUpdateDTO(BaseDataclass):
    name: str
    notification_address: str

@dataclass(frozen = True)
class WebhookDTO(BaseDataclass):
    id: str
    user_id: str
    name: str
    secret: str
    notificator_address: str

@dataclass(frozen=True)
class WebhookChechDTO(BaseDataclass):
    id: str
    user_id: str
    name: str
    notification_address: str