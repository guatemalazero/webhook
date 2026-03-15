from dotenv import load_dotenv
from fastapi import FastAPI
from api.endpoints.exceptions import setup_exceptions
from api.endpoints.auth import router as auth_router
from api.endpoints.navigation import router as nav_router
from api.endpoints.webhook_crud import router as webhook_crud_router
from api.endpoints.webhook_business import router as webhook_business_router
from api.endpoints.notificator.telegram import router as notificator_telegram_router
from api.middlewares.test_middleware import TestMiddleware

load_dotenv()

app = FastAPI()
app.include_router(auth_router)
app.include_router(nav_router)
app.include_router(webhook_crud_router)
app.include_router(webhook_business_router)
app.include_router(notificator_telegram_router)

app.add_middleware(TestMiddleware)

setup_exceptions(app)