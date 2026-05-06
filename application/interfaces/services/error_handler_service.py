from typing import (
    Protocol,
    Optional
)
from domain.exceptions.base_exceptions import BaseError

class ErrorHandlerServiceInterface(Protocol):
    def database_exception(self, e: Exception) -> Optional[BaseError]: ...
