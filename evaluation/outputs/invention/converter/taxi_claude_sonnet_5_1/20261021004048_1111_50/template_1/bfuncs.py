from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 is non-negative (greater than or equal to zero)."""
    return var_bindings["v1"]["speed"] >= 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 does not exceed a reasonable upper bound for urban taxi driving."""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_1

