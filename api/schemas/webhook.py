from typing import (
    Annotated,
    Optional
)
from pydantic import (
    BaseModel,
    StringConstraints
)

Name = Annotated[str, StringConstraints(min_length=1, max_length=25)]

class WebhookCreateSchema(BaseModel):
    name: Name
    notification_id: str

class WebhookUpdateSchema(BaseModel):
    name: Optional[Name] = None
    notification_id: Optional[str] = None

class WebhookOutSchema(BaseModel):
    name: Name
    secret: str
    notification_id: Optional[str] = None