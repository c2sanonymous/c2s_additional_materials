from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in context v1 is positive."""
    return var_bindings["v1"]["timestamp"] > 0

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in context v1 does not exceed a sufficiently large future bound."""
    return var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1

