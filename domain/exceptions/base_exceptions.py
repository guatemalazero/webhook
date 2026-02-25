from dataclasses import dataclass
from typing import (
    Any,
    Optional
)

@dataclass(eq=False)
class DomainError(Exception):
    code: str = "domain_error"
    message: str = "Domain Error"
    meta: Optional[dict[str, Any]] = None

    def __str__(self):
        return self.message
    
@dataclass(eq=False)
class NotFoundError(DomainError):
    code: str = "not_found_error"
    message: str = "Not Found Error"

@dataclass(eq=True)
class WrongDataError(DomainError):
    code: str = "wrong_data_error"
    message: str = "Wrong Data Error"