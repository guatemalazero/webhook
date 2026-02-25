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
from deps import (
    create_webhook,
    update_webhook,
    delete_webhook,
    webhooks_list,
    user_id,
    uow,
)

router = APIRouter(
    prefix="/webhookcrud"
)

@router.post("/create")
async def _(
    data: WebhookCreateSchema, 
    create_webhook: create_webhook,
    user_id: user_id ,
    uow: uow
):
    dto = WebhookCreateDTO(**data.model_dump())
    webhook_id = await create_webhook(user_id, dto, uow)

    await uow.commit()

    return {
        "operation": "success",
        "webhook_id": webhook_id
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

@router.get("/list")
async def _(
    user_id: user_id,
    webhooks_list: webhooks_list,
    uow: uow
):
    result = await webhooks_list(user_id=user_id, uow=uow)

    output = {}
    for indx, webhook in enumerate(result, 1):
        output[indx] = WebhookOutSchema(**webhook.to_dict()).model_dump()

    return output