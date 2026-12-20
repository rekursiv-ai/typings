class LoadedKernel:
    def __getattr__(self, name: str) -> object: ...

def get_kernel(
    repo_id: str,
    *,
    revision: str | None = ...,
    version: int | None = ...,
) -> LoadedKernel: ...
