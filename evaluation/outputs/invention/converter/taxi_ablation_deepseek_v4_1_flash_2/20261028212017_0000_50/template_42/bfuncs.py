from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2's grpid is between v1's grpid plus 5 and v1's grpid plus 10, and the timestamp difference between v2 and v1 is positive and within a certain moderate time window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 5) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 10) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speed recorded in v2 and the speed recorded in v1, divided by the timestamp difference between v2 and v1, does not exceed a certain maximum average acceleration bound"""
    return abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_2

