from fla.ops.cp import FLACPContext

import torch

def chunk_gated_delta_rule_fwd(
    q: torch.Tensor,
    k: torch.Tensor,
    v: torch.Tensor,
    g: torch.Tensor,
    beta: torch.Tensor,
    scale: float,
    initial_state: torch.Tensor | None,
    output_final_state: bool,
    state_v_first: bool = ...,
    cu_seqlens: torch.LongTensor | None = ...,
    cp_context: FLACPContext | None = ...,
    chunk_indices: torch.LongTensor | None = ...,
    chunk_offsets: torch.LongTensor | None = ...,
    use_gate_in_kernel: bool = ...,
    A_log: torch.Tensor | None = ...,
    dt_bias: torch.Tensor | None = ...,
    chunk_size: int = ...,
    return_intermediate_states: bool = ...,
    disable_recompute: bool = ...,
    use_graph: bool = ...,
) -> tuple[
    torch.Tensor,
    torch.Tensor,
    torch.Tensor,
    torch.Tensor | None,
    torch.Tensor | None,
    torch.Tensor | None,
    torch.Tensor | None,
    torch.Tensor | None,
    torch.Tensor | None,
]: ...
