from argparse import Namespace

from numpy import ndarray
from torch import nn

class SyncNetInstance(nn.Module):
    def __init__(self, *, device: str | None = ...) -> None: ...
    def loadParameters(self, path: str) -> None: ...
    def evaluate(
        self,
        opt: Namespace,
        videofile: str,
    ) -> tuple[ndarray, ndarray, ndarray]: ...
