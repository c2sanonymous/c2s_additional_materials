from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the latitude recorded in v1 lies within a certain valid latitude interval for the SmartCity"""
    return (var_bindings["v1"]["latitude"] >= _N_THRESHOLD_1) and (var_bindings["v1"]["latitude"] <= _N_THRESHOLD_2)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the longitude recorded in v1 lies within a certain valid longitude interval for the SmartCity"""
    return (var_bindings["v1"]["longitude"] >= _N_THRESHOLD_3) and (var_bindings["v1"]["longitude"] <= _N_THRESHOLD_4)

