from dataclasses import dataclass
from domain.exceptions.base_exceptions import (
    NotFoundError
)

@dataclass(frozen=True)
class WebhookNotFoundError(NotFoundError):
    code: str = "webhook_not_found_error"