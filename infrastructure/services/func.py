import secrets
from datetime import (
    datetime,
    timezone
)

class Func:
    def create_pk(self, width: int = 20) -> str:
        pk = secrets.token_hex(width//4)

        return pk
    
    def get_time(self, tz: timezone):
        return datetime.now(tz)