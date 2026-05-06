import os
from httpx import (
    AsyncClient,
    Timeout,
    Limits
)
from datetime import (
    timedelta,
    timezone
)
from passlib.context import CryptContext
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker
)
from infrastructure.database.uow import UnitOfWork
from infrastructure.services.password_service import PasswordHashService
from infrastructure.services.jwt_service import JWTService
from infrastructure.services.refresh_service import RefreshTokenService
from infrastructure.services.func import Func
from infrastructure.services.telegram_service import TelegramService
from infrastructure.services.url_secret_service import UrlSecretService
from infrastructure.services.error_handler_service import ErrorHandlerService

load_dotenv()

# Остальные зависимости #
refresh_expire_time = timedelta(days=2)
refresh_cookie_expire_time = 172800
access_expire_time = timedelta(minutes=15)
access_cookie_expire_time = 900
utc_timezone = timezone.utc
http_client = AsyncClient(
    base_url="https://api.telegram.org",
    timeout=Timeout(
        connect=5,
        write=5,
        read=120,
        pool=10
    ),
    limits= Limits(
        max_connections=100,
        max_keepalive_connections=20
    ),
    follow_redirects=False
)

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
func = Func(
    delay=2
)
telegram_service = TelegramService(http_client=http_client)
error_handler_service = ErrorHandlerService()


# Функции #
async def get_uow():
    async with UnitOfWork(
        uow_factory=sessionmaker,
        error_handler_service=error_handler_service
    ) as session:
        yield session

def get_jwt_service():
    return jwt_service

def get_refresh_service():
    return refresh_service