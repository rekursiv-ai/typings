from collections.abc import Callable
from typing import ClassVar

class Autotuner:
    # A class-level callable, not a method: tests replace it on the class.
    do_bench: ClassVar[Callable[..., float]]
    def __getitem__(
        self,
        grid: tuple[int, ...] | Callable[[dict[str, int]], tuple[int, ...]],
    ) -> Callable[..., object]: ...
