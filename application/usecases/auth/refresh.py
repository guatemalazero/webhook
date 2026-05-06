from application.interfaces.services.refresh_service import RefreshTokenServiceInterface
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.jwt_service import JWTServiceInterface
from domain.exceptions.auth_exceptions import RefreshTokenExpiredError

class RefreshUsecase:
    def __init__(
        self,
        refresh_service: RefreshTokenServiceInterface,
        jwt: JWTServiceInterface
    ):
        self._hasher = refresh_service
        self._jwt = jwt

    async def __call__(
        self,
        uow: UnitOfWorkInterface,
        refresh_token: str,
    ) -> str:
        hashed_token = self._hasher.hash(token=refresh_token)

        token = await uow.token.get_token(token_hash=hashed_token)

        if token is None or token.revoked:
            raise RefreshTokenExpiredError()
        
        access_token = self._jwt.create_jwt(user_id=token.user_id)

        return access_token