from datetime import datetime
from typing import (
    Optional,
    Annotated
)
from pydantic import (
    BaseModel,
    StringConstraints,
)

Login = Annotated[str, StringConstraints(max_length=20, min_length=3)]
Password = Annotated[str, StringConstraints(min_length=10)]

class UserCreateSchema(BaseModel):
    login: Login
    password: Password

class UserLoginSchema(BaseModel):
    login: Login
    password: Password

class UserOutSchema(BaseModel):
    login: Login

class UserUpdateSchema(BaseModel):
    login: Optional[Login] = None
    password: Optional[Password] = None

class WebhookSchema(BaseModel):
    pass

class RefreshTokenSchema(BaseModel):
    token_hash: str
    expires_at: datetime