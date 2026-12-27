from collections.abc import Sequence

from torch import Tensor

class TensorDescriptor:
    base: Tensor
    shape: list[int]
    strides: list[int]
    block_shape: list[int]
    padding: str
    round_f32_to_tf32: bool
    def __init__(
        self,
        base: Tensor,
        shape: Sequence[int],
        strides: Sequence[int],
        block_shape: Sequence[int],
        padding: str = ...,
        round_f32_to_tf32: bool = ...,
    ) -> None: ...
    @staticmethod
    def from_tensor(
        tensor: Tensor,
        block_shape: Sequence[int],
        padding: str = ...,
        round_f32_to_tf32: bool = ...,
    ) -> TensorDescriptor: ...
