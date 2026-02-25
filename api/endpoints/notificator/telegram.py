from fastapi import APIRouter
from api.schemas.notificator.telegram import CreateTelegramNotificatorSchema
from deps import (
    create_telegram_notificator,
    uow
)
from domain.dtos.notificator.telegram import CreateTelegramDTO

router = APIRouter(
    prefix="/notificator/telegram"
)

@router.post("/create")
async def _(
    data: CreateTelegramNotificatorSchema,
    create: create_telegram_notificator
):
    dto = CreateTelegramDTO(**data.model_dump())
    secret = await create(data=dto, uow=uow)

    return {
        "secret": secret
    }