from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 equals the carid recorded in v2, and the grpid recorded in v2 minus the grpid recorded in v1 is between 2 and 4 inclusive, and the speed recorded in v1 is significantly high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= 4) and (var_bindings["v1"]["speed"] >= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular angular difference between the direction recorded in v2 and the direction recorded in v1 does not exceed a certain tolerance"""
    return min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_2

