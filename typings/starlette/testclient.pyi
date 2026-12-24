from collections.abc import MutableMapping, Sequence
from types import TracebackType
from typing import Any, Self

from anyio.from_thread import BlockingPortal

import httpx2

class TestClient(httpx2.Client):
    app: Any
    portal: BlockingPortal | None
    def __init__(
        self,
        app: Any,
        base_url: str = ...,
        *,
        follow_redirects: bool = ...,
        **kwargs: Any,
    ) -> None: ...
    def __enter__(self) -> Self: ...
    def websocket_connect(
        self,
        url: str,
        subprotocols: Sequence[str] | None = ...,
        **kwargs: object,
    ) -> WebSocketTestSession: ...

class WebSocketTestSession:
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...
    def send_text(self, data: str) -> None: ...
    def send_bytes(self, data: bytes) -> None: ...
    def close(self, code: int = 1000, reason: str | None = None) -> None: ...
    def receive(self) -> MutableMapping[str, Any]: ...
    def receive_text(self) -> str: ...
    def receive_bytes(self) -> bytes: ...
