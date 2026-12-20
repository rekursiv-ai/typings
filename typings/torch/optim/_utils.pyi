from collections.abc import Iterator
from contextlib import contextmanager

@contextmanager
def preserve_state_dtype_on_load(preserve_dtype: bool = True) -> Iterator[None]: ...
