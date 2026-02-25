from passlib.context import CryptContext

class PasswordHashService:
    def __init__(
        self,
        *,
        hash_config: CryptContext
    ):
        self._config = hash_config

    def hash(self, password: str) -> str:
        return self._config.hash(password)
    
    def verify(self, plain_password: str, hashed_password: str) -> bool:
        return self._config.verify(plain_password, hashed_password)