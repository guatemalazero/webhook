from fastapi import (
    APIRouter,
    Request
)
from application.interfaces.database.uow import UnitOfWorkInterface
from dependencies.fastapi import (
    uow,
    process_webhook
)

router = APIRouter(
    prefix="/webhookbusiness",
    tags=["Webhook Business Logic"]
)

@router.post("/process/{secret}")
async def _(
    secret: str,
    uow: uow,
    process_webhook: process_webhook,
    request: Request
):
    raw_body = await request.body()
    headers = dict(request.headers)

    await process_webhook(raw_body=raw_body, headers=headers, uow=uow, secret=secret)

    await uow.commit()

    return {
        "status": "accepted"
    }