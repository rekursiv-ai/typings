from collections.abc import Callable, Iterable, Mapping, Sequence
from typing import Any, Literal, NotRequired, Protocol, TypedDict, overload

from botocore.awsrequest import AWSResponse
from botocore.config import Config

__all__ = [
    "S3Client",
    "SecretValue",
    "SecretsManagerClient",
    "SecretsManagerExceptions",
    "Session",
]

class SecretValue(TypedDict, total=False):
    Name: str
    SecretString: str
    SecretBinary: bytes

class SecretsManagerExceptions(Protocol):
    @property
    def ResourceNotFoundException(self) -> type[Exception]: ...
    @property
    def InvalidRequestException(self) -> type[Exception]: ...

class SecretsManagerClient(Protocol):
    @property
    def exceptions(self) -> SecretsManagerExceptions: ...
    def get_secret_value(self, *, SecretId: str) -> SecretValue: ...
    def create_secret(self, *, Name: str, SecretString: str) -> dict[str, str]: ...
    def put_secret_value(
        self,
        *,
        SecretId: str,
        SecretString: str,
    ) -> dict[str, str]: ...
    def delete_secret(
        self,
        *,
        SecretId: str,
        ForceDeleteWithoutRecovery: bool,
    ) -> dict[str, str]: ...

class S3Object(TypedDict):
    Key: str
    Size: int
    ETag: str

class S3ObjectPage(TypedDict):
    Contents: NotRequired[list[S3Object]]

class S3Upload(TypedDict):
    Key: str
    UploadId: str

class S3UploadPage(TypedDict):
    Uploads: NotRequired[list[S3Upload]]

class S3Part(TypedDict):
    PartNumber: int
    ETag: str

class S3PartPage(TypedDict):
    Parts: NotRequired[list[S3Part]]

class S3Parts(TypedDict):
    Parts: Sequence[S3Part]

class S3Written(TypedDict):
    ETag: str

class S3Body(Protocol):
    def read(self) -> bytes: ...

class S3Read(TypedDict):
    Body: S3Body

class S3PartCopied(TypedDict):
    CopyPartResult: S3Written

class S3UploadCreated(TypedDict):
    UploadId: str

class S3CopySource(TypedDict):
    Bucket: str
    Key: str

class S3Paginator[PageT](Protocol):
    def paginate(self, **kwargs: str) -> Iterable[PageT]: ...

class ClientEvents(Protocol):
    def register(
        self,
        event_name: str,
        handler: Callable[..., AWSResponse],
    ) -> None: ...

class ClientMeta(Protocol):
    @property
    def events(self) -> ClientEvents: ...

class S3Client(Protocol):
    @property
    def meta(self) -> ClientMeta: ...
    @overload
    def get_paginator(
        self,
        operation_name: Literal["list_objects_v2"],
    ) -> S3Paginator[S3ObjectPage]: ...
    @overload
    def get_paginator(
        self,
        operation_name: Literal["list_multipart_uploads"],
    ) -> S3Paginator[S3UploadPage]: ...
    @overload
    def get_paginator(
        self,
        operation_name: Literal["list_parts"],
    ) -> S3Paginator[S3PartPage]: ...
    def get_object(self, *, Bucket: str, Key: str) -> S3Read: ...
    def delete_object(self, *, Bucket: str, Key: str) -> Mapping[str, object]: ...
    def put_object(
        self,
        *,
        Bucket: str,
        Key: str,
        Body: bytes,
        ContentMD5: str = ...,
        IfNoneMatch: str = ...,
    ) -> S3Written: ...
    def create_multipart_upload(self, *, Bucket: str, Key: str) -> S3UploadCreated: ...
    def upload_part(
        self,
        *,
        Bucket: str,
        Key: str,
        UploadId: str,
        PartNumber: int,
        Body: bytes,
        ContentMD5: str = ...,
    ) -> S3Written: ...
    def upload_part_copy(
        self,
        *,
        Bucket: str,
        Key: str,
        UploadId: str,
        PartNumber: int,
        CopySource: S3CopySource,
        CopySourceRange: str = ...,
    ) -> S3PartCopied: ...
    def complete_multipart_upload(
        self,
        *,
        Bucket: str,
        Key: str,
        UploadId: str,
        MultipartUpload: S3Parts,
        IfNoneMatch: str = ...,
    ) -> S3Written: ...
    def generate_presigned_url(
        self,
        ClientMethod: str,
        *,
        Params: Mapping[str, str],
        ExpiresIn: int = ...,
    ) -> str: ...

class Session:
    def __init__(
        self,
        *,
        profile_name: str | None = ...,
        region_name: str | None = ...,
        aws_access_key_id: str | None = ...,
        aws_secret_access_key: str | None = ...,
        aws_session_token: str | None = ...,
    ) -> None: ...
    @overload
    def client(
        self,
        service_name: Literal["secretsmanager"],
    ) -> SecretsManagerClient: ...
    @overload
    def client(
        self,
        service_name: Literal["s3"],
        *,
        endpoint_url: str | None = ...,
        config: Config | None = ...,
    ) -> S3Client: ...
    @overload
    def client(self, service_name: str, **kwargs: Any) -> Any: ...
    def resource(self, service_name: str, **kwargs: Any) -> Any: ...
