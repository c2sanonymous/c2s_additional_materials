from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 equals the carid recorded in v2"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid recorded in v2 equals the grpid recorded in v1 plus one"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the circular angular difference between the direction recorded in v2 and the direction recorded in v1 to the timestamp difference between v2 and v1 does not exceed a certain upper bound"""
    return (180 - abs(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) - 180)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1

