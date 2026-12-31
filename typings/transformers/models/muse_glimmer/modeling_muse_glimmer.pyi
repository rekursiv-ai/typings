from typing import override

from torch import Tensor, nn

from .configuration_muse_glimmer import MuseGlimmerConfig
from ...cache_utils import Cache

class MuseGlimmerRMSNorm(nn.Module):
    variance_epsilon: float
    weight: nn.Parameter

    def __init__(
        self,
        hidden_size: int | None = ...,
        eps: float = ...,
        with_scale: bool = ...,
    ) -> None: ...
    def _norm(self, hidden_states: Tensor) -> Tensor: ...
    @override
    def forward(self, hidden_states: Tensor) -> Tensor: ...

class MuseGlimmerCausalLMOutputWithPast:
    logits: Tensor

class MuseGlimmerForConditionalGeneration(nn.Module):
    config: MuseGlimmerConfig
    lm_head: nn.Linear

    def __init__(self, config: MuseGlimmerConfig) -> None: ...
    @override
    def forward(
        self,
        input_ids: Tensor | None = ...,
        *,
        attention_mask: Tensor | None = ...,
        position_ids: Tensor | None = ...,
        cache: Cache | None = ...,
        use_cache: bool | None = ...,
        **kwargs: object,
    ) -> MuseGlimmerCausalLMOutputWithPast: ...
