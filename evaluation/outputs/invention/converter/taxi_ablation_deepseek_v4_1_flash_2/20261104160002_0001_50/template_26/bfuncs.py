from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2's grpid is between v1's grpid plus 2 and v1's grpid plus 4, and the timestamp difference between v2 and v1 is positive and within a certain short time window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both the speed recorded in v1 and the speed recorded in v2 are sufficiently low"""
    return (var_bindings["v1"]["speed"] <= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_2)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain angular bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360, 360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360)) <= _N_THRESHOLD_3

