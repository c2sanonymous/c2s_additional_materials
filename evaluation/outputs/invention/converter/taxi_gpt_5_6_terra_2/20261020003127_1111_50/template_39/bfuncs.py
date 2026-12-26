from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 have the same carid, v2.grpid equals v1.grpid plus 2, v3.grpid equals v2.grpid plus 2, and v3.timestamp minus v1.timestamp is positive and within a certain short collection window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 2) and ((var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and v3.timestamp is greater than v2.timestamp"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between (v2.timestamp minus v1.timestamp) divided by 2 and (v3.timestamp minus v2.timestamp) divided by 2 does not exceed a configured cadence-consistency tolerance"""
    return abs(((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 2) - ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) / 2)) <= _N_THRESHOLD_2

