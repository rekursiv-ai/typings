from collections.abc import Callable
from types import FunctionType
from typing import ClassVar, Generic, ParamSpec, Protocol, TypeVar

from numpy.typing import NDArray

import numpy as np

from triton import language
from triton.language import dtype

_P = ParamSpec("_P")
_R = TypeVar("_R")

class InterpretedFunction(Generic[_P, _R]):
    fn: FunctionType
    arg_names: list[str]
    pre_run_hooks: list[Callable[..., object]]
    rewritten_fn: ClassVar[dict[Callable[..., object], Callable[..., object]]]
    # A class-level callable, not a method: tests replace it on the class.
    run: ClassVar[Callable[..., object]]
    def __init__(self, fn: Callable[_P, _R]) -> None: ...
    def rewrite(self) -> Callable[..., object]: ...
    def __call__(self, *args: _P.args, **kwargs: _P.kwargs) -> _R: ...
    def __getitem__(
        self,
        grid: tuple[int, ...] | Callable[[dict[str, int]], tuple[int, ...]],
    ) -> Callable[..., object]: ...
    def warmup(
        self,
        *args: object,
        grid: tuple[int, ...] | Callable[[dict[str, int]], tuple[int, ...]],
        **kwargs: object,
    ) -> object: ...

class GridExecutor:
    fn: Callable[..., object]
    def __init__(
        self,
        fn: Callable[..., object],
        arg_names: list[str],
        grid: tuple[int, ...] | Callable[[dict[str, object]], tuple[int, ...]],
        pre_run_hooks: list[Callable[..., object]] = ...,
    ) -> None: ...
    def __call__(self, *args: object, **kwargs: object) -> None: ...

class TensorHandle:
    data: NDArray[np.generic]
    # Qualified: inside this class body a bare ``dtype`` names the field.
    dtype: language.dtype
    def __init__(self, data: NDArray[np.generic], dtype: language.dtype) -> None: ...

type _BinaryOp = Callable[
    [NDArray[np.generic], NDArray[np.generic]],
    NDArray[np.generic],
]

class InterpreterBuilder:
    # Class-level callables, not methods: tests replace them on the class.
    binary_op: ClassVar[
        Callable[
            [InterpreterBuilder, TensorHandle, TensorHandle, _BinaryOp],
            TensorHandle,
        ]
    ]
    create_dot: ClassVar[
        Callable[
            [
                InterpreterBuilder,
                TensorHandle,
                TensorHandle,
                TensorHandle,
                object,
                object,
            ],
            TensorHandle,
        ]
    ]
    create_fp_trunc: ClassVar[
        Callable[[InterpreterBuilder, TensorHandle, dtype], TensorHandle]
    ]
    def cast_impl(self, src: TensorHandle, dst_type: dtype) -> TensorHandle: ...
    def create_fp_to_fp(
        self,
        src: TensorHandle,
        dst_type: dtype,
        rounding_mode: object,
    ) -> TensorHandle: ...

# What ``_patch_lang_tensor`` reads of its scope, Triton's ``_LangPatchScope``.
class _SetAttr(Protocol):
    def set_attr(self, obj: object, name: str, value: object) -> None: ...

def _patch_lang_tensor(tensor: type, scope: _SetAttr) -> None: ...
