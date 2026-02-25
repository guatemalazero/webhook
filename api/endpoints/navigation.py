from fastapi import APIRouter
from deps import (
    uow,
    user_id,
    private_office
)
from api.schemas.user import UserOutSchema

router = APIRouter(
    prefix="/nav"
)

@router.get("/user")
async def _(uow: uow, private_office: private_office, user_id: user_id):
    user = await private_office(uow=uow, user_id=user_id)
    schema = UserOutSchema(**user.to_dict())

    return schema.model_dump()