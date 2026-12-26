from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, v2.grpid equals v1.grpid plus 2, v2.timestamp is greater than v1.timestamp, and the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between v1.direction and v2.direction divided by v2.timestamp minus v1.timestamp does not exceed a certain physically plausible upper bound for taxi heading-change rate"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_2

