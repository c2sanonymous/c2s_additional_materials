from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1 and v2 are different"""
    return var_bindings["v1"]["timestamp"] != var_bindings["v2"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both the speed recorded in v1 and the speed recorded in v2 are zero"""
    return (var_bindings["v1"]["speed"] == 0) and (var_bindings["v2"]["speed"] == 0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimal absolute angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain upper bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_1

