from typing import (
    Any,
    Callable,
    MutableMapping,
    Awaitable
)
import time

ASGIApp = Callable[[MutableMapping, Callable, Callable], Awaitable[None]]
Message = MutableMapping[str, Any]
Scope = MutableMapping[str, Any]
Receive = Callable[[], Awaitable[Message]]
Send = Callable[[Message], Awaitable[None]]

class TestMiddleware:
    def __init__(
        self,
        app: ASGIApp
    ):
        self._app = app

    async def __call__(
        self, 
        scope: Scope, 
        receive: Receive,
        send: Send
    ):
        start = time.perf_counter()

        await self._app(scope, receive, send)

        end = time.perf_counter()

        print(end - start)