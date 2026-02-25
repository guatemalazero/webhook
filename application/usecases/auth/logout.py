from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.refresh_service import RefreshTokenServiceInterface

class LogoutUsecase:
    def __init__(
        self,
        refresh_token_service: RefreshTokenServiceInterface
    ):
        self._refresh = refresh_token_service

    async def __call__(
        self,
        uow: UnitOfWorkInterface,
        plain_token: str
    ) -> None:
        token_hash = self._refresh.hash(plain_token)

        token = await uow.token.get_token(token_hash = token_hash)

        if token is not None and not token.revoked:
            await uow.token.revoke_token(token_hash=token_hash)