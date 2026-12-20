# Only the errors this repo catches or raises in tests; see ``__init__.pyi`` for
# why the package is stubbed at all.

from httpx import Response

class EntryNotFoundError(Exception): ...

class RemoteEntryNotFoundError(OSError, EntryNotFoundError):
    def __init__(
        self,
        message: str,
        *,
        response: Response,
        server_message: str | None = ...,
    ) -> None: ...

class LocalEntryNotFoundError(FileNotFoundError, EntryNotFoundError): ...
