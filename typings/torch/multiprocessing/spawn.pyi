from collections.abc import Callable, Sequence
from multiprocessing.process import BaseProcess
from typing import Self, override

from torch.numa.binding import NumaOptions

ENV_VAR_PARALLEL_START = ...
log = ...
__all__ = [
    "ProcessContext",
    "ProcessException",
    "ProcessExitedException",
    "ProcessRaisedException",
    "SpawnContext",
    "spawn",
    "start_processes",
]

class ProcessException(Exception):
    __slots__ = ...
    def __init__(self, msg: str, error_index: int, pid: int) -> None: ...
    @override
    def __reduce__(self) -> tuple[type[Self], tuple[object, ...]]: ...

class ProcessRaisedException(ProcessException):
    def __init__(self, msg: str, error_index: int, error_pid: int) -> None: ...

class ProcessExitedException(ProcessException):
    __slots__ = ...
    def __init__(
        self,
        msg: str,
        error_index: int,
        error_pid: int,
        exit_code: int,
        signal_name: str | None = ...,
    ) -> None: ...
    @override
    def __reduce__(self) -> tuple[type[Self], tuple[object, ...]]: ...

class ProcessContext:
    def __init__(
        self,
        processes: Sequence[BaseProcess],
        error_files: Sequence[str],
    ) -> None: ...
    def pids(self) -> list[int]: ...
    def join(
        self,
        timeout: float | None = ...,
        grace_period: float | None = ...,
    ) -> bool: ...

class SpawnContext(ProcessContext):
    def __init__(
        self,
        processes: Sequence[BaseProcess],
        error_files: Sequence[str],
    ) -> None: ...

def start_processes(
    fn: Callable[..., object],
    args: tuple[object, ...] = ...,
    nprocs: int = ...,
    join: bool = ...,
    daemon: bool = ...,
    start_method: str = ...,
    numa_options: NumaOptions | None = ...,
) -> ProcessContext | None: ...
def spawn(
    fn: Callable[..., object],
    args: tuple[object, ...] = ...,
    nprocs: int = ...,
    join: bool = ...,
    daemon: bool = ...,
    start_method: str = ...,
) -> ProcessContext | None: ...
