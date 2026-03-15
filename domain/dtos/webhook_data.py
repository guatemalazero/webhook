from dataclasses import dataclass
from typing import (
    Any,
    Optional
)
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class CreateWebhookDataDTO(BaseDataclass):
    headers: dict[str, Any]
    raw_body: bytes
    parsed_body: Any

@dataclass(frozen=True)
class WebhookDataDTO(BaseDataclass):
    id: str
    headers: dict[str, Any]
    raw_body: bytes
    parsed_body: dict[str, Any]

@dataclass(frozen=True)
class WebhookDataFilterDTO(BaseDataclass):
    id: Optional[str] = None