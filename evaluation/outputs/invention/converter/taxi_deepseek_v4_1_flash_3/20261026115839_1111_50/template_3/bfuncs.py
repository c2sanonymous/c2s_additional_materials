from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in context v1 is below a negligible threshold."""
    return var_bindings["v1"]["speed"] < _N_THRESHOLD_1

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The direction recorded in context v1 lies within a valid azimuth range from 0 degrees to 360 degrees."""
    return (var_bindings["v1"]["direction"] >= _N_THRESHOLD_2) and (var_bindings["v1"]["direction"] < _N_THRESHOLD_3)

