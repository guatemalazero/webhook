from dataclasses import dataclass
from domain.exceptions.base_exceptions import (
    NotFoundError
)

@dataclass(eq=False)
class WebhookNotFoundError(NotFoundError):
    code: str = "webhook_not_found_error"