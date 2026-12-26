from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 is non-consecutive after v1 (v2.grpid - v1.grpid >= 2), and the elapsed time v2.timestamp - v1.timestamp is positive and within a certain time window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v2.direction, computed modulo 360 degrees, divided by the elapsed time v2.timestamp - v1.timestamp does not exceed a certain upper bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360, 360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_2

