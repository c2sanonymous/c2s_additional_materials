from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (i.e., carid of v1 equals carid of v2)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps of v1 and v2 is positive and within a certain small range"""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) > 0) and (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions recorded in v1 and v2 divided by the absolute difference between their timestamps does not exceed a certain upper bound"""
    return (var_bindings["v1"]["timestamp"] == var_bindings["v2"]["timestamp"]) or ((min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_2))

