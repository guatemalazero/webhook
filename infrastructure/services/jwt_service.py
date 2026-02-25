from datetime import (
    datetime,
    timedelta
)
from jose import (
    jwt,
    JWTError,
    ExpiredSignatureError
)
from typing import (
    Any
)

class JWTService:
    def __init__(
        self,
        secret_key: str,
        algorithm: str,
        access_time: int
    ):
        self._secret_key = secret_key
        self._algorithm = algorithm
        self._access_time = access_time

    def create_jwt(
        self,
        *,
        user_id: str,
        # user_role: UserRole
    ) -> str:
        now = datetime.now()
        expire = now + timedelta(hours=self._access_time)

        payload = {
            "user_id": user_id,
            # "user_role": user_role,
            "exp": expire
        }

        return jwt.encode(claims=payload, key=self._secret_key, algorithm=self._algorithm)
    
    def decode(
        self,
        token: str
    ) -> dict[str, Any]:
        try:
            decoded_token = jwt.decode(token=token, key=self._secret_key, algorithms=self._algorithm)
            return decoded_token
        except ExpiredSignatureError:
            raise ValueError("Token Expired")
        except JWTError:
            raise ValueError("Invalid Token")
