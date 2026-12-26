from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute speed value in v1 does not exceed a certain speed upper bound, and its absolute direction value does not exceed a separate direction upper bound."""
    return (abs(var_bindings["v1"]["speed"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v1"]["direction"]) <= _N_THRESHOLD_2)

