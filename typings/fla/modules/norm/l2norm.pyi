import torch

def l2norm_fwd(
    x: torch.Tensor,
    eps: float = ...,
    output_dtype: torch.dtype | None = ...,
) -> tuple[torch.Tensor, torch.Tensor]: ...
def l2norm_bwd(
    y: torch.Tensor,
    rstd: torch.Tensor,
    dy: torch.Tensor,
    eps: float = ...,
) -> torch.Tensor: ...
