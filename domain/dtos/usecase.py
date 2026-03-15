from dataclasses import dataclass

@dataclass(frozen = True)
class RegistrationUsecaseReturnDTO:
    access_token: str
    refresh_token: str

@dataclass(frozen=True)
class LoginUsecaseReturnDTO:
    access_token: str
    refresh_token: str

@dataclass(frozen=True)
class CreateTelegramNotificatorUsecaseReturnDTO:
    secret: str

@dataclass(frozen=True)
class CreateWebhookUsecaseReturnDTO:
    webhook_id: str
    endpoint_url: str