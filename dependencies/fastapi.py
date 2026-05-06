from typing import Annotated
from fastapi import (
    Depends,
    Request
)
from infrastructure.worker.tasks.webhook import (
    webhook_process,
    create_notificator_telegram
)
from infrastructure.services.enqueue_service import EnqueueService
from application.interfaces.database.uow import UnitOfWorkInterface
from application.interfaces.services.jwt_service import JWTServiceInterface
from application.usecases.auth.register import RegistrationUsecase
from application.usecases.auth.login import LoginUsecase
from application.usecases.navigation.private_office import PrivateOfficeUsecase
from application.usecases.auth.refresh import RefreshUsecase
from application.usecases.auth.logout import LogoutUsecase
from application.usecases.webhooks_crud.create import CreateWebhookUsecase
from application.usecases.webhooks_crud.update import UpdateWebhookUsecase
from application.usecases.webhooks_crud.delete import DeleteWebhookUsecase
from application.usecases.navigation.webhooks_list import WebhooksListUsecase
from application.usecases.notificator.telegram.create import CreateTelegramNotificatorUsecase
from application.usecases.webhooks_business.process import ProcessWebhookUsecase
from dependencies.base import (
    get_uow,
    get_jwt_service,
    password_service,
    jwt_service,
    refresh_service,
    func,
    refresh_expire_time,
    utc_timezone,
    url_secret_service,
    telegram_service
)
from domain.exceptions.auth_exceptions import (
    RefreshTokenExpiredError,
    AccessTokenExpiredError
)
from domain.enums import TaskKind

# Остальные зависимости #
task_registry = {
    TaskKind.CREATE_TELEGRAM_NOTIFICATOR: create_notificator_telegram,
    TaskKind.PROCESS_WEBHOOK: webhook_process
}

# Service зависимости #
enqueue_service = EnqueueService(
    registry=task_registry
)

# Usecase зависимости #
registration_usecase = RegistrationUsecase(
    password_service=password_service,
    jwt=jwt_service,
    refresh=refresh_service,
    func = func,
    expires=refresh_expire_time,
    timezone=utc_timezone
)
login_usecase = LoginUsecase(
    refresh_service=refresh_service,
    password_service=password_service, 
    jwt_service=jwt_service,
    func=func,
    expires = refresh_expire_time,
    timezone=utc_timezone
)
private_office_usecase = PrivateOfficeUsecase()
refresh_usecase = RefreshUsecase(refresh_service=refresh_service, jwt=jwt_service)
logout_usecase = LogoutUsecase(refresh_token_service=refresh_service)
create_webhook_usecase = CreateWebhookUsecase(
    url_secret_service=url_secret_service,
    func=func
)
update_webhook_usecase = UpdateWebhookUsecase()
delete_webhook_usecase = DeleteWebhookUsecase()
webhooks_list_usecase = WebhooksListUsecase()
create_notificator_usecase = CreateTelegramNotificatorUsecase(
    url_secret_service=url_secret_service, 
    telegram_service=telegram_service,
    enqueue_service=enqueue_service
)
process_webhook_usecase = ProcessWebhookUsecase(url_secret_service=url_secret_service, enqueue_service=enqueue_service)


# Функции #
def access_cookie_token(request: Request) -> str:
    token = request.cookies.get("access_token")
    if token is None:
        raise AccessTokenExpiredError()

    return token

def refresh_cookie_token(request: Request) -> str:
    token = request.cookies.get("refresh_token")

    if token is None:
        raise RefreshTokenExpiredError()
    
    return token
 
def get_user_id(
    token: str = Depends(access_cookie_token),
    jwt: JWTServiceInterface = Depends(get_jwt_service)
) -> str:
    payload = jwt.decode(token)
    return payload["user_id"]

def get_registration_usecase() -> RegistrationUsecase:
    return registration_usecase

def get_login_usecase() -> LoginUsecase:
    return login_usecase

def get_private_office_usecase() -> PrivateOfficeUsecase:
    return private_office_usecase

def get_refresh_usecase() -> RefreshUsecase:
    return refresh_usecase

def get_logout_usecase() -> LogoutUsecase:
    return logout_usecase

def get_create_webhook_usecase() -> CreateWebhookUsecase:
    return create_webhook_usecase

def get_update_webhook_usecase() -> UpdateWebhookUsecase:
    return update_webhook_usecase

def get_delete_webhook_usecase() -> DeleteWebhookUsecase:
    return delete_webhook_usecase

def get_webhooks_list_usecase() -> WebhooksListUsecase:
    return webhooks_list_usecase

def get_create_notificator_usecase() -> CreateTelegramNotificatorUsecase:
    return create_notificator_usecase

def get_process_webhook_usecase() -> ProcessWebhookUsecase:
    return process_webhook_usecase

# Annotated #
uow = Annotated[UnitOfWorkInterface, Depends(get_uow)]
jwt = Annotated[JWTServiceInterface, Depends(get_jwt_service)]
registration = Annotated[RegistrationUsecase, Depends(get_registration_usecase)]
login = Annotated[LoginUsecase, Depends(get_login_usecase)]
private_office = Annotated[PrivateOfficeUsecase, Depends(get_private_office_usecase)]
refresh = Annotated[RefreshUsecase, Depends(get_refresh_usecase)]
logout = Annotated[LogoutUsecase, Depends(get_logout_usecase)]
user_id = Annotated[str, Depends(get_user_id)]
refresh_token = Annotated[str, Depends(refresh_cookie_token)]
create_webhook = Annotated[CreateWebhookUsecase, Depends(get_create_webhook_usecase)]
update_webhook = Annotated[UpdateWebhookUsecase, Depends(get_update_webhook_usecase)]
delete_webhook = Annotated[DeleteWebhookUsecase, Depends(get_delete_webhook_usecase)]
webhooks_list = Annotated[WebhooksListUsecase, Depends(get_webhooks_list_usecase)]
create_telegram_notificator = Annotated[CreateTelegramNotificatorUsecase, Depends(get_create_notificator_usecase)]
process_webhook = Annotated[ProcessWebhookUsecase, Depends(get_process_webhook_usecase)]