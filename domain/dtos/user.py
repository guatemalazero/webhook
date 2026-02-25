from dataclasses import dataclass
from domain.dtos._base_dataclass import BaseDataclass
from domain.dtos.webhook import WebhookDTO

@dataclass(frozen=True)
class UserCreateDTO(BaseDataclass):
    login: str
    password: str

@dataclass(frozen=True)
class UserLoginDTO(BaseDataclass):
    login: str
    password: str

@dataclass(frozen=True)
class UserDTO(BaseDataclass):
    login: str
    password_hash: str

@dataclass(frozen=True)
class UserAuthCheckDTO(BaseDataclass):
    id: str
    password_hash: str

@dataclass(frozen=True)
class UserWithWebhooksDTO(UserDTO):
    webhooks: list[WebhookDTO]