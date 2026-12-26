from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same vehicle"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3 are consecutive records of that vehicle in sequence"""
    return (abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1) and (abs(var_bindings["v2"]["grpid"] - var_bindings["v3"]["grpid"]) == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v3 is sufficiently high"""
    return var_bindings["v3"]["speed"] >= 0.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the sum of the absolute difference in direction between v1 and v2 and the absolute difference in direction between v2 and v3 does not exceed a certain threshold"""
    return abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) + abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]) <= 1.0

