from typing import (
    Any,
    Optional
)
from dataclasses import dataclass
from domain.dtos._base_dataclass import BaseDataclass
from domain.enums import NotificatorKind

@dataclass(frozen=True)
class CreateNotificatorDTO(BaseDataclass):
    user_id: str
    kind: NotificatorKind
    meta: dict[str, Any]

@dataclass(frozen=True)
class NotificatorDTO(BaseDataclass):
    id: str
    user_id: str
    kind: NotificatorKind
    meta: dict[str, Any]

@dataclass(frozen=True)
class NotificatorFilterDTO(BaseDataclass):
    id: Optional[str] = None
    user_id: Optional[str] = None
    kind: Optional[NotificatorKind] = None