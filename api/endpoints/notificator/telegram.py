from fastapi import APIRouter
from api.schemas.notificator.telegram import CreateTelegramNotificatorSchema
from dependencies.fastapi import (
    user_id,
    create_telegram_notificator,
    uow,
)
from domain.dtos.notificator.telegram import CreateTelegramDTO

router = APIRouter(
    prefix="/notificator/telegram",
    tags=["Notificators"]
)

@router.post("/create")
async def _(
    data: CreateTelegramNotificatorSchema,
    user_id: user_id,
    uow: uow,
    create: create_telegram_notificator
):
    dto = CreateTelegramDTO(**data.model_dump())
    secret = await create(data=dto, uow=uow, user_id=user_id)

    await uow.commit()

    return {
        "secret": secret
    }