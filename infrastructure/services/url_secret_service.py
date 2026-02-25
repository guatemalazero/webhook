from secrets import token_hex
from hashlib import sha256

class UrlSecretService:

    def create(self) -> str:
        return token_hex(40//4)

    def hash(self, secret: str) -> str:
        return sha256(secret.encode()).hexdigest()