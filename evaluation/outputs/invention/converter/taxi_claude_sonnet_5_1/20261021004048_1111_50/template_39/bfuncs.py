from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 exceeds the grpid of v1 by at least 2 and at most 4, both the speed recorded in v1 and the speed recorded in v2 exceed a certain moderate threshold indicating the vehicle is actively in motion, and the minimum angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain small threshold indicating a consistent heading across the span"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_1) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speed recorded in v1 and the speed recorded in v2 does not exceed a certain moderate upper bound"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= _N_THRESHOLD_3

