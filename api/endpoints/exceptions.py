from fastapi import (
    FastAPI,
    Request,
)
from fastapi.responses import JSONResponse
from domain.exceptions.auth_exceptions import (
    UserNotFoundError,
    UserAlreadyExistError,
    RefreshTokenExpiredError,
    AccessTokenExpiredError,
)
from domain.exceptions.webhook_crud_exceptions import (
    WebhookNotFoundError as WebhookNotFoundCrud
)

from domain.exceptions.webhook_business_exceptions import (
    WebhookNotFoundError as WebhookNotFoundBusiness,
    RequiredJSON
)

def setup_exceptions(app: FastAPI) -> None:
    
    @app.exception_handler(UserNotFoundError)
    async def _(request: Request, exc: UserNotFoundError):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 404)
    
    @app.exception_handler(UserAlreadyExistError)
    async def _(request: Request, exc: UserAlreadyExistError):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 409)

    @app.exception_handler(RefreshTokenExpiredError)
    async def _(request: Request, exc: RefreshTokenExpiredError):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 401)
    
    @app.exception_handler(AccessTokenExpiredError)
    async def _(request: Request, exc: AccessTokenExpiredError):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 401)
    
    @app.exception_handler(WebhookNotFoundCrud)
    async def _(request: Request, exc: WebhookNotFoundCrud):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 404)
    
    @app.exception_handler(WebhookNotFoundBusiness)
    async def _(request: Request, exc: WebhookNotFoundBusiness):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 404)
    
    @app.exception_handler(RequiredJSON)
    async def _(request: Request, exc: RequiredJSON):
        return JSONResponse({"detail": exc.message, "code": exc.code}, 415)
    