from pydantic import BaseModel

class CreateTelegramNotificatorSchema(BaseModel):
    bot_token: str
    