from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in context v1 is nonnegative."""
    return var_bindings["v1"]["speed"] >= 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in context v1 is at or below a reasonable upper limit for taxi travel."""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_1

