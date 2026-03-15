from fastapi import APIRouter
from api.schemas.webhook import (
    WebhookCreateSchema,
    WebhookUpdateSchema,
    WebhookOutSchema
)
from domain.dtos.webhook import (
    WebhookCreateDTO,
    WebhookUpdateDTO
)
from dependencies.fastapi import (
    create_webhook,
    update_webhook,
    delete_webhook,
    webhooks_list,
    user_id,
    uow,
)

router = APIRouter(
    prefix="/webhookcrud",
    tags=["Webhook CRUD Logic"]
)

@router.post("/create")
async def _(
    data: WebhookCreateSchema, 
    create_webhook: create_webhook,
    user_id: user_id ,
    uow: uow
):
    dto = WebhookCreateDTO(**data.model_dump())
    usecase_return = await create_webhook(user_id, dto, uow)

    await uow.commit()

    return {
        "operation": "success",
        "webhook_id": usecase_return.webhook_id,
        "endpoint_url": usecase_return.endpoint_url
    }

@router.post("/update/{id}")
async def _(
    id: str,
    user_id: user_id,
    data: WebhookUpdateSchema,
    uow: uow,
    update_webhook: update_webhook
):
    dto = WebhookUpdateDTO(**data.model_dump())
    await update_webhook(id = id, user_id=user_id, data = dto, uow = uow)

    await uow.commit()

    return {
        "operation": "success"
    }

@router.post("/delete/{id}")
async def _(
    id: str,
    user_id: user_id,
    uow: uow,
    delete_webhook: delete_webhook
):
    await delete_webhook(id = id, user_id=user_id, uow=uow)
    
    await uow.commit()

    return {
        "operation": "success"
    }