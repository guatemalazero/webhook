from dataclasses import dataclass
from domain.exceptions.base_exceptions import (
    NotFoundError,
    WrongDataError
)

@dataclass(eq=False)
class UserNotFoundError(NotFoundError):
    code: str = "user_not_found_error"

@dataclass(eq=False)
class UserAlreadyExistError(WrongDataError):
    code: str = "user_already_exist_error"

@dataclass(eq=False)
class RefreshTokenExpiredError(WrongDataError):
    code: str = "refresh_code_expired_error"

@dataclass(eq=False)
class AccessTokenExpiredError(WrongDataError):
    code: str = "access_code_expired_error"