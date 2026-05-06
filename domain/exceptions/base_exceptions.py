from dataclasses import dataclass
from typing import (
    Any,
    Optional
)

@dataclass(eq=False)
class BaseError(Exception):
    code: str = "base_error"
    message: str = "Base Error"
    meta: Optional[dict[str, Any]] = None

    def __str__(self):
        return self.message
    
@dataclass(eq=False)
class NotFoundError(BaseError):
    code: str = "not_found_error"
    message: str = "Not Found Error"

@dataclass(eq=True)
class WrongDataError(BaseError):
    code: str = "wrong_data_error"
    message: str = "Wrong Data Error"