from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in context v1 is greater than or equal to zero."""
    return var_bindings["v1"]["grpid"] >= 0

