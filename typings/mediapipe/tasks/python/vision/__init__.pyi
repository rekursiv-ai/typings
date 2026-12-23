from enum import Enum
from typing import Self

from mediapipe import Image
from mediapipe.tasks.python import BaseOptions

class RunningMode(Enum):
    IMAGE = ...

class FaceLandmarkerOptions:
    def __init__(
        self,
        *,
        base_options: BaseOptions,
        running_mode: RunningMode,
        num_faces: int,
    ) -> None: ...

class NormalizedLandmark:
    x: float
    y: float

class FaceLandmarkerResult:
    face_landmarks: list[list[NormalizedLandmark]]

class FaceLandmarker:
    @classmethod
    def create_from_options(cls, options: FaceLandmarkerOptions) -> FaceLandmarker: ...
    def detect(self, image: Image) -> FaceLandmarkerResult: ...
    def __enter__(self) -> Self: ...
    def __exit__(self, *args: object) -> None: ...
