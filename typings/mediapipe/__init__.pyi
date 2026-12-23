from enum import Enum

from numpy import ndarray

class ImageFormat(Enum):
    SRGB = ...

class Image:
    def __init__(self, *, image_format: ImageFormat, data: ndarray) -> None: ...
