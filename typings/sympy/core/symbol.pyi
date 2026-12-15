from typing import Self

from sympy.core.expr import AtomicExpr

class Symbol(AtomicExpr):
    name: str
    def __new__(cls, name: str, **assumptions: bool) -> Self: ...
