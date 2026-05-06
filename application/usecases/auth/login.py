from datetime import (
    timedelta,
    timezone
)
from application.interfaces.services.password_service import PasswordHashServiceInterface
from application.interfaces.services.jwt_service import JWTServiceInterface
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.refresh_service import RefreshTokenServiceInterface
from application.interfaces.services.func import FuncInterface
from domain.dtos.user import UserLoginDTO
from domain.dtos.refresh_token import RefreshTokenCreateDTO
from domain.dtos.usecase import LoginUsecaseReturnDTO
from domain.exceptions.auth_exceptions import UserNotFoundError

class LoginUsecase:
    def __init__(
        self,
        password_service: PasswordHashServiceInterface,
        refresh_service: RefreshTokenServiceInterface,
        jwt_service: JWTServiceInterface,
        func: FuncInterface,
        
        expires: timedelta,
        timezone: timezone
    ):
        self._password_service = password_service
        self._refresh = refresh_service
        self._jwt = jwt_service
        self._func = func

        self._expires = expires
        self._timezone = timezone
        
    async def __call__(
        self,
        login_data: UserLoginDTO,
        uow: UnitOfWorkInterface
    ) -> LoginUsecaseReturnDTO:
        user = await uow.user.get_user_by_login(login=login_data.login)
        if user is None:
            raise UserNotFoundError()
        
        if self._password_service.verify(
            plain_password=login_data.password,
            hashed_password=user.password_hash
        ) is False:
            raise UserNotFoundError()
        
        refresh_token = self._refresh.create()
        refresh_token_hash = self._refresh.hash(refresh_token)
        dto = RefreshTokenCreateDTO(
            user_id = user.id,
            token_hash=refresh_token_hash,
            expires_at=self._func.get_time(self._timezone) + self._expires
        )
        await uow.token.create_token(dto.to_dict())

        access_token = self._jwt.create_jwt(user_id=user.id)

        return LoginUsecaseReturnDTO(
            access_token=access_token,
            refresh_token=refresh_token
        )