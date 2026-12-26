from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 is not sufficiently high (the taxi is not clearly in motion)."""
    return var_bindings["v1"]["speed"] < _N_THRESHOLD_1

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The direction recorded in v1 lies within a valid and reasonable azimuth range."""
    return (var_bindings["v1"]["direction"] >= _N_THRESHOLD_2) and (var_bindings["v1"]["direction"] < _N_THRESHOLD_3)

