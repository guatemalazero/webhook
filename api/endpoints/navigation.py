from fastapi import APIRouter
from dependencies.fastapi import (
    uow,
    user_id,
    private_office,
    webhooks_list
)
from api.schemas.user import UserOutSchema
from api.schemas.webhook import WebhookOutSchema

router = APIRouter(
    prefix="/nav",
    tags=["Navigation"]
)

@router.get("/user")
async def _(uow: uow, private_office: private_office, user_id: user_id):
    user = await private_office(uow=uow, user_id=user_id)
    schema = UserOutSchema(**user.to_dict())

    return schema.model_dump()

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