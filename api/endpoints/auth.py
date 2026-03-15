from fastapi import (
    APIRouter,
    Response
)
from api.schemas.user import (
    UserCreateSchema,
    UserLoginSchema,
)
from domain.dtos.user import (
    UserCreateDTO,
    UserLoginDTO
)
from dependencies.fastapi import (
    uow,
    refresh_token,
    registration,
    refresh,
    login,
    logout,
)
from dependencies.base import (
    access_cookie_expire_time,
    refresh_cookie_expire_time
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

@router.post("/register")
async def _(
        request_data: UserCreateSchema, 
        uow: uow, 
        registration: registration, 
        response: Response,
):
    dto = UserCreateDTO(**request_data.model_dump())
    data = await registration(user_data=dto, uow=uow)

    response.set_cookie(
        key="access_token",
        value=data.access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=access_cookie_expire_time,
        path="/",
    )
    response.set_cookie(
        key = "refresh_token",
        value = data.refresh_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=refresh_cookie_expire_time,
        path="/"
    )

    await uow.commit()

    return {
        "operation": "success",
        "access_token": data.access_token,
        "refresh_token": data.refresh_token
    }

@router.post("/login")
async def _(request_data: UserLoginSchema, uow: uow, login: login, response: Response):
    dto = UserLoginDTO(**request_data.model_dump())
    data = await login(login_data=dto, uow=uow)

    response.set_cookie(
        key="access_token",
        value=data.access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=access_cookie_expire_time,
        path="/",
    )
    response.set_cookie(
        key = "refresh_token",
        value = data.refresh_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=refresh_cookie_expire_time,
        path="/"
    )

    await uow.commit()

    return {
        "operation": "success",
        "access_token": data.access_token,
        "refresh_token": data.refresh_token
    }

@router.post("/refresh")
async def _(refresh: refresh, uow: uow, refresh_token_cookie: refresh_token, response: Response):
    access_token = await refresh(uow=uow, refresh_token=refresh_token_cookie)

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=access_cookie_expire_time,
        path="/",
    )

    return {
        "operation": "success",
        "access_token": access_token
    }

@router.post("/logout")
async def _(uow: uow, logout: logout, refresh_token: refresh_token, response: Response):
    await logout(uow=uow, plain_token=refresh_token)

    response.delete_cookie(
        key="access_token"
    )
    response.delete_cookie(
        key="refresh_token"
    )

    await uow.commit()

    return {
        "operation": "success"
    }
