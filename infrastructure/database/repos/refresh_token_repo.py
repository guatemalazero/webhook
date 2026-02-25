from typing import (
    Any,
    Optional
)
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import (
    select,
    update
)
from infrastructure.database.models import RefreshToken
from domain.dtos.refresh_token import RefreshTokenDTO
from datetime import datetime

class RefreshTokenRepo:
    def __init__(
        self,
        async_sesion: AsyncSession
    ):
        self._async_session = async_sesion
    
    async def create_token(self, data: dict[str, Any]) -> str:
        refresh_token = RefreshToken(**data)

        self._async_session.add(refresh_token)
        await self._async_session.flush()

        return refresh_token.id

    async def get_token(self, token_hash: str) -> Optional[RefreshTokenDTO]:
        statement = select(RefreshToken).where(
            RefreshToken.token_hash == token_hash,
            RefreshToken.revoked == False,
            RefreshToken.expires_at > datetime.now()
        )

        token = await self._async_session.execute(statement)
        token = token.scalar_one_or_none()

        if token is None:
            return None
        
        return RefreshTokenDTO(
            user_id = token.user_id,
            token_hash=token_hash,
            revoked=token.revoked,
            expires_at=token.expires_at
        )
    
    async def revoke_token(self, token_hash: str) -> None:
        statement = update(RefreshToken).where(
            RefreshToken.token_hash == token_hash
        ).values(
            revoked = True
        )

        await self._async_session.execute(statement)