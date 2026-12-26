from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in v1 is sufficiently close to zero."""
    return var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in v1 exceeds a sufficiently large value that represents a reasonable upper bound for plausible recording times."""
    return var_bindings["v1"]["timestamp"] >= _N_THRESHOLD_2

