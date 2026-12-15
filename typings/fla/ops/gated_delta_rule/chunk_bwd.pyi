from fla.ops.cp import FLACPContext

import torch

def chunk_gated_delta_rule_bwd(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    g: torch.Tensor,
    beta: torch.Tensor,
    A: torch.Tensor,
    scale: float,
    initial_state: torch.Tensor | None,
    do: torch.Tensor,
    dht: torch.Tensor | None,
    state_v_first: bool = ...,
    cu_seqlens: torch.LongTensor | None = ...,
    cp_context: FLACPContext | None = ...,
    chunk_indices: torch.LongTensor | None = ...,
    use_gate_in_kernel: bool = ...,
    g_input: torch.Tensor | None = ...,
    A_log: torch.Tensor | None = ...,
    dt_bias: torch.Tensor | None = ...,
    chunk_size: int = ...,
    w: torch.Tensor | None = ...,
    v_new: torch.Tensor | None = ...,
    h: torch.Tensor | None = ...,
) -> tuple[
    torch.Tensor,
    torch.Tensor,
    torch.Tensor,
    torch.Tensor,
    torch.Tensor,
    torch.Tensor | None,
    torch.Tensor | None,
    torch.Tensor | None,
]: ...
