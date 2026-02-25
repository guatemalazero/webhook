from fastapi import (
    APIRouter,
    Request
)

router = APIRouter(
    prefix="webhookbusiness"
)

@router.post("/point/{secret}")
async def _(secret: str, request: Request):
    pass