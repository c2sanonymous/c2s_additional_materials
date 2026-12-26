from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in v1 is not negative."""
    return var_bindings["v1"]["grpid"] >= 0

