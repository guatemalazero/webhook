from dataclasses import dataclass
from typing import Optional
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class WebhookCreateDTO(BaseDataclass):
    name: str
    notification_id: str

@dataclass(frozen=True)
class WebhookUpdateDTO(BaseDataclass):
    name: str
    notification_id: str

@dataclass(frozen = True)
class WebhookDTO(BaseDataclass):
    id: str
    user_id: str
    name: str
    secret_hashed: str
    notification_id: str

@dataclass(frozen=True)
class WebhookFilterDTO(BaseDataclass):
    id: Optional[str] = None
    user_id: Optional[str] = None
    name: Optional[str] = None 
    secret_hashed: Optional[str] = None
    notification_id: Optional[str] = None