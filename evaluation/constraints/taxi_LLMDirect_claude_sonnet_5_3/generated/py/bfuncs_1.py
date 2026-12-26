from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference in direction between v1 and v2 exceeds a certain threshold"""
    return abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) > 50.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is sufficiently lower than the speed in v1 or both speeds are sufficiently low"""
    return (var_bindings["v2"]["speed"] < var_bindings["v1"]["speed"] - 30.0) or (((var_bindings["v1"]["speed"] <= 70.0) and (var_bindings["v2"]["speed"] <= 70.0)))

