import os
from datetime import (
    timedelta,
    timezone
)
from passlib.context import CryptContext
from typing import Annotated
from fastapi import (
    Depends,
    Request
)
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker
)
from domain.exceptions.auth import (
    RefreshTokenExpiredError,
    AccessTokenExpiredError
)
from infrastructure.database.uow import UnitOfWork
from infrastructure.services.password_service import PasswordHashService
from infrastructure.services.jwt_service import JWTService
from infrastructure.services.refresh_service import RefreshTokenService
from infrastructure.services.func import Func
from infrastructure.services.url_secret_service import UrlSecretService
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
from application.usecases.webhooks_crud.webhooks_list import WebhooksListUsecase
from application.usecases.notificator.telegram.create import CreateTelegramNotificatorUsecase

load_dotenv()

# Остальные зависимости #
refresh_expire_time = timedelta(days=2)
refresh_cookie_expire_time = 172800
access_expire_time = timedelta(minutes=15)
access_cookie_expire_time = 900
utc_timezone = timezone.utc

# DB Зависимости #
engine = create_async_engine(os.getenv("DB_URL"))
sessionmaker = async_sessionmaker(engine)

# Service зависимости # 
password_hash_config = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)
password_service = PasswordHashService(hash_config=password_hash_config)
jwt_service = JWTService(
    secret_key=os.getenv("SECRET_KEY"),
    algorithm="HS256",
    access_time=access_cookie_expire_time
)
refresh_service = RefreshTokenService()
url_secret_service = UrlSecretService()

func = Func()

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
create_webhook_usecase = CreateWebhookUsecase()
update_webhook_usecase = UpdateWebhookUsecase()
delete_webhook_usecase = DeleteWebhookUsecase()
webhooks_list_usecase = WebhooksListUsecase()
create_notificator_usecase = CreateTelegramNotificatorUsecase(url_secret_service=url_secret_service)

# Функции #
async def get_uow():
    async with UnitOfWork(sessionmaker) as session:
        yield session

def get_jwt_service():
    return jwt_service

def get_refresh_service():
    return refresh_service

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

async def access_cookie_token(request: Request) -> str:
    token = request.cookies.get("access_token")
    if token is None:
        raise AccessTokenExpiredError()

    return token

async def refresh_cookie_token(request: Request) -> str:
    token = request.cookies.get("refresh_token")

    if token is None:
        raise RefreshTokenExpiredError()
    
    return token
 
async def get_user_id(
    token: str = Depends(access_cookie_token),
    jwt: JWTServiceInterface = Depends(get_jwt_service)
) -> str:
    payload = jwt.decode(token)
    return payload["user_id"]

    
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
refresh_token_service = Annotated[RefreshTokenService, Depends(get_refresh_service)]
create_webhook = Annotated[CreateWebhookUsecase, Depends(get_create_webhook_usecase)]
update_webhook = Annotated[UpdateWebhookUsecase, Depends(get_update_webhook_usecase)]
delete_webhook = Annotated[DeleteWebhookUsecase, Depends(get_delete_webhook_usecase)]
webhooks_list = Annotated[WebhooksListUsecase, Depends(get_webhooks_list_usecase)]
create_telegram_notificator = Annotated[CreateTelegramNotificatorUsecase, Depends(get_create_notificator_usecase)]