from typing import (
    Protocol,
    Any
)

class JWTServiceInterface(Protocol):
    def create_jwt(
        self, *, 
        user_id: str, 
        #user_role: UserRole
    ) -> str: ...
    def decode(self, token: str) -> dict[str, Any]: ...