from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in context v1 is non-negative and does not exceed a certain plausible maximum."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and (var_bindings["v1"]["speed"] <= _N_THRESHOLD_2)

