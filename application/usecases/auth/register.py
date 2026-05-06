from datetime import (
    timedelta,
    timezone
)
from application.interfaces.services.password_service import PasswordHashServiceInterface
from application.interfaces.services.jwt_service import JWTServiceInterface
from application.interfaces.services.refresh_service import RefreshTokenServiceInterface
from application.interfaces.services.func import FuncInterface
from application.interfaces.database.uow import UnitOfWorkInterface
from domain.dtos.user import UserCreateDTO
from domain.dtos.refresh_token import RefreshTokenCreateDTO
from domain.dtos.usecase import RegistrationUsecaseReturnDTO
from domain.exceptions.auth_exceptions import UserAlreadyExistError

class RegistrationUsecase:
    def __init__(
        self,
        password_service: PasswordHashServiceInterface,
        jwt: JWTServiceInterface ,
        refresh: RefreshTokenServiceInterface,
        func: FuncInterface,

        expires: timedelta,
        timezone: timezone
    ):
        self._password_service = password_service
        self._jwt = jwt
        self._refresh = refresh
        self._func = func
        
        self._timezone = timezone
        self._expires = expires

    async def __call__(
        self,
        user_data: UserCreateDTO,
        uow: UnitOfWorkInterface
    ) -> RegistrationUsecaseReturnDTO:
        if await uow.user.get_user_by_login(login=user_data.login):
            raise UserAlreadyExistError()
        
        password_hash = self._password_service.hash(user_data.password)
        user_id = await uow.user.create_user(login=user_data.login, password_hash=password_hash)
        
        refresh_token = self._refresh.create()
        refresh_token_hash = self._refresh.hash(refresh_token)
        dto = RefreshTokenCreateDTO(
            user_id=user_id,
            token_hash=refresh_token_hash,
            expires_at=self._func.get_time(self._timezone) + self._expires
        )
        await uow.token.create_token(dto.to_dict())

        access_token = self._jwt.create_jwt(user_id=user_id)

        return RegistrationUsecaseReturnDTO(
            access_token=access_token,
            refresh_token=refresh_token
        )
