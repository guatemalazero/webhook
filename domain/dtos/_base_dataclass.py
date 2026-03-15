from dataclasses import asdict
from typing import Any

class BaseDataclass:
    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
    
    def filter_to_dict(self) -> dict[str, Any]:
        return {
            k: v for k, v in asdict(self).items() if v is not None
        }