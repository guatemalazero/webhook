from dataclasses import asdict

class BaseDataclass:
    def to_dict(self):
        return asdict(self)