from dataclasses import dataclass
from datetime import datetime
from domain.dtos._base_dataclass import BaseDataclass

@dataclass(frozen=True)
class RefreshTokenDTO(BaseDataclass):
    user_id: str
    token_hash: str
    revoked: bool
    expires_at: datetime

@dataclass(frozen=True)
class RefreshTokenCreateDTO(BaseDataclass):
    user_id: str
    token_hash: str
    expires_at: str