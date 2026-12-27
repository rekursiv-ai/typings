from typing import override

from torch import Tensor, nn

from .configuration_qwen4_moe import Qwen4MoeTextConfig
from ...cache_utils import Cache

class Qwen4MoeCausalLMOutputWithPast:
    logits: Tensor
    past_key_values: Cache | None

class Qwen4MoeTextModel(nn.Module):
    config: Qwen4MoeTextConfig
    layers: nn.ModuleList

    def __init__(self, config: Qwen4MoeTextConfig) -> None: ...

class Qwen4MoeForCausalLM(nn.Module):
    config: Qwen4MoeTextConfig
    model: Qwen4MoeTextModel
    lm_head: nn.Linear

    def __init__(self, config: Qwen4MoeTextConfig) -> None: ...
    @override
    def forward(
        self,
        input_ids: Tensor | None = ...,
        attention_mask: Tensor | None = ...,
        position_ids: Tensor | None = ...,
        cache: Cache | None = ...,
        inputs_embeds: Tensor | None = ...,
        use_cache: bool | None = ...,
        **kwargs: object,
    ) -> Qwen4MoeCausalLMOutputWithPast: ...

class Qwen4MoeTextNGramEmbedding(nn.Module):
    layer_multipliers: Tensor
    ngram_heads_vocab_sizes: Tensor
    ngram_heads_offsets: Tensor
    ngram_embedding: nn.Embedding

    def __init__(
        self,
        config: Qwen4MoeTextConfig,
        embedding_dim: int,
        layer_idx: int,
        ple_layer_index: int = ...,
    ) -> None: ...
    @override
    def forward(
        self,
        input_ids: Tensor,
        cache: Cache | None,
        **kwargs: object,
    ) -> Tensor: ...

class Qwen4MoeTextPLELayer(nn.Module):
    def __init__(
        self,
        config: Qwen4MoeTextConfig,
        layer_idx: int,
        ple_layer_index: int,
    ) -> None: ...
    @override
    def forward(
        self,
        hidden_states: Tensor,
        input_ids: Tensor,
        cache: Cache | None,
        conv_mask: Tensor | None = ...,
        **kwargs: object,
    ) -> Tensor: ...
