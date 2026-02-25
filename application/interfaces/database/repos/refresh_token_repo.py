from typing import (
    Protocol,
    Any,
    Optional
)
from domain.dtos.refresh_token import RefreshTokenDTO

class RefreshTokenRepoInterface(Protocol):
    async def create_token(self, data: dict[str, Any]) -> str: ...
    async def get_token(self, token_hash: str) -> Optional[RefreshTokenDTO]: ...
    async def revoke_token(self, token_hash: str) -> None: ...