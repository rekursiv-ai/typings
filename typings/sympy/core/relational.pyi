from typing import Self

from sympy.logic.boolalg import Boolean

class Relational(Boolean):
    def __new__(cls, lhs: object, rhs: object, rop: str | None = ...) -> Self: ...

class Equality(Relational):
    def __new__(cls, lhs: object, rhs: object) -> Self: ...

Rel = Relational
Eq = Equality
