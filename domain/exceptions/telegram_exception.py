from dataclasses import dataclass
from domain.exceptions.base_exceptions import WrongDataError

@dataclass(eq=False)
class InvalidToken(WrongDataError):
    code: str = "invalid_telegram_token"