from typing import TypeVar, Protocol

R = TypeVar("R")

class DecoratedTask(Protocol[R]):
    async def __call__(self, task_id: str) -> R: ...
    async def kiq(self, task_id: str) -> None: ...