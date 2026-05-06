from dataclasses import dataclass
from domain.exceptions.base_exceptions import BaseError

@dataclass(eq=False)
class DatabaseError(BaseError):
    code: str = "database error"
    message: str = "Database not available"

@dataclass(eq=False)
class UniqueConstraintFailed(BaseError):
    code: str = "unique_constraint_failed"
    message: str = "Unique Constraint Failed"

@dataclass(eq=False)
class NullConstraintFailed(BaseError):
    code: str = "null_constraint_failed"
    message: str = "Null Constraint Failed"

@dataclass(eq=False)
class ForeignKeyFailed(BaseError):
    code: str = "foreign_key_failed"
    message: str = "Foreign Key Failed"

@dataclass(eq=False)
class UnknownIntegrityError(BaseError):
    code: str = "unknown_integrity_error"
    message: str = "Unknown Integrity Error"