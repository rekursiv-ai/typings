from collections.abc import Callable, Sequence

from sympy import (
    core as core,
    functions as functions,
    logic as logic,
    printing as printing,
)
from sympy.core.basic import Basic as Basic
from sympy.core.expr import (
    AtomicExpr as AtomicExpr,
    Expr as Expr,
)
from sympy.core.function import Function as Function
from sympy.core.mod import Mod as Mod
from sympy.core.numbers import (
    Integer as Integer,
    Number as Number,
)
from sympy.core.relational import (
    Eq as Eq,
    Rel as Rel,
)
from sympy.core.symbol import Symbol as Symbol
from sympy.functions.elementary.miscellaneous import (
    Max as Max,
    Min as Min,
)

def sympify(a: object) -> Basic: ...
def lambdify(
    args: Sequence[Basic] | Basic,
    expr: object,
    modules: str | Sequence[str] | None = ...,
) -> Callable[..., object]: ...
