from collections.abc import Sequence

from numpy import ndarray
from torch import Tensor, nn

class MTCNN(nn.Module):
    def __init__(
        self,
        *,
        image_size: int = ...,
        select_largest: bool = ...,
        device: str | None = ...,
    ) -> None: ...
    def __call__(self, img: ndarray) -> Tensor | None: ...
    def detect(
        self,
        img: ndarray,
        *,
        landmarks: bool,
    ) -> tuple[ndarray | None, Sequence[float | None], ndarray | None]: ...
    def extract(
        self,
        img: ndarray,
        batch_boxes: ndarray,
        save_path: str | None,
    ) -> Tensor: ...

class InceptionResnetV1(nn.Module):
    def __init__(self, pretrained: str | None = ..., classify: bool = ...) -> None: ...
    def __call__(self, x: Tensor) -> Tensor: ...
