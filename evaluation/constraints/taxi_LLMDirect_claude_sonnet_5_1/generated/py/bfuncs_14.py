from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 reports a speed above a certain high threshold"""
    return var_bindings["v1"]["speed"] > 55.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the rate of direction change (computed as the absolute angular difference between the directions reported in v1 and v2 divided by the time interval between their timestamps) does not exceed a certain angular velocity threshold"""
    return abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 35.0

