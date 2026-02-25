from typing import Protocol
from datetime import timezone

class FuncInterface(Protocol):
    def get_time(self, tz: timezone): ...
