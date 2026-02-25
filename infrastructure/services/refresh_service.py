from hashlib import sha256
from secrets import token_urlsafe

class RefreshTokenService:
    def create(self) -> str:
        return token_urlsafe(32)

    def hash(self, token: str) -> str:
        return sha256(token.encode()).hexdigest()