from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and the grpid recorded in v2 minus the grpid recorded in v1 is between 2 and 4 inclusive"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= 4))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of the speed recorded in v2 and the ratio of the circular angular difference between the direction recorded in v2 and the direction recorded in v1 to the timestamp difference between v2 and v1 does not exceed a certain upper bound"""
    return var_bindings["v2"]["speed"] * (min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= _N_THRESHOLD_1

