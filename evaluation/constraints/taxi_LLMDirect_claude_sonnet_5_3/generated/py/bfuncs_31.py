from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is near zero"""
    return var_bindings["v2"]["speed"] <= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2 and v1 is sufficiently small"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 0.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference in direction between v1 and v2 does not exceed a certain threshold"""
    return abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) <= 0.0

