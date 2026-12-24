from collections.abc import Mapping
from typing import Literal

class Config:
    def __init__(
        self,
        *,
        signature_version: str | None = ...,
        max_pool_connections: int = ...,
        s3: Mapping[str, str | bool] | None = ...,
        retries: Mapping[str, str | int] | None = ...,
        request_checksum_calculation: Literal["when_supported", "when_required"]
        | None = ...,
        response_checksum_validation: Literal["when_supported", "when_required"]
        | None = ...,
    ) -> None: ...
