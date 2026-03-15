from dataclasses import dataclass
from domain.exceptions.base_exceptions import (
    NotFoundError,
    WrongDataError
)

@dataclass(eq=False)
class WebhookNotFoundError(NotFoundError):
    code: str = "webhook_not_found_error"

@dataclass(eq=False)
class RequiredJSON(WrongDataError):
    code: str = "json_required_for_webhooks"