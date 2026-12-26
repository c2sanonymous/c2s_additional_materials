from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is above a certain threshold"""
    return var_bindings["v1"]["speed"] > 10.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is above a certain threshold"""
    return var_bindings["v2"]["speed"] > 10.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference in direction between v1 and v2 is below a certain threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) < 45.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between the timestamps of v2 and v1 does not exceed a certain upper bound"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 5.0

