from dataclasses import dataclass
from typing import Any
from domain.enums import (
    TaskKind,
    TaskStatus
)
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class TaskDTO(BaseDataclass):
    id: str
    status: TaskStatus
    kind: TaskKind
    payload: dict[str, Any]

@dataclass(frozen=True)
class TaskCreateDTO(BaseDataclass):
    kind: TaskKind
    payload: dict[str, Any]