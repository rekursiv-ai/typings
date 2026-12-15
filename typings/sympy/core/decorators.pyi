from collections.abc import Callable

def _sympifyit[**P, R](
    arg: str,
    retval: object = ...,
) -> Callable[[Callable[P, R]], Callable[P, R]]: ...
