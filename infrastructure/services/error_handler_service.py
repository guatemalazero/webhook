from typing import Optional
from sqlalchemy.exc import (
    IntegrityError,
    DBAPIError,
    SQLAlchemyError
)
from asyncpg.exceptions import (
    UniqueViolationError,
    NotNullViolationError,
    ForeignKeyViolationError
)
from domain.exceptions.database_exceptions import (
    DatabaseError,
    UnknownIntegrityError,
    UniqueConstraintFailed,
    NullConstraintFailed,
    ForeignKeyFailed
)

from domain.exceptions.base_exceptions import BaseError

class ErrorHandlerService:
    _integrity_error_registry = {
        UniqueViolationError: UniqueConstraintFailed,
        NotNullViolationError: NullConstraintFailed,
        ForeignKeyViolationError: ForeignKeyFailed
    }

    def __init__(
        self
    ):
        pass

    def database_exception(self, e: Exception) -> Optional[BaseError]:
        if not isinstance(e, SQLAlchemyError):
            return None

        if isinstance(e, IntegrityError):
            error = self._integrity_error_registry.get(type(e.orig))

            if error is None:
                return UnknownIntegrityError(
                    message=str(e),
                    code=e.code
                )
            else:
                return error()
        elif isinstance(e, DBAPIError):
            return DatabaseError()
        
        else:
            return DatabaseError()