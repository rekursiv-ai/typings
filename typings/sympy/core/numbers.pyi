from typing import Self

from sympy.core.expr import AtomicExpr

class Number(AtomicExpr): ...

class Integer(Number):
    def __new__(cls, i: int) -> Self: ...
