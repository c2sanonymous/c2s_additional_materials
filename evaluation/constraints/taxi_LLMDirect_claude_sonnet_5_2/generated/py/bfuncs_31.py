from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference between the directions in v1 and v2 is close to 180 degrees (within a certain range around 180 degrees)"""
    return abs(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) - 180) <= 30.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum of the speed in v1 and the speed in v2 is below a certain threshold"""
    return min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) <= 55.0

