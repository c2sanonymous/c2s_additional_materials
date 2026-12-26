from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions reported in v1 and v2 exceeds a certain large threshold"""
    return (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) > 90.0) and (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) < 360 - 90.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average of the speeds reported in v1 and v2 does not exceed a certain threshold"""
    return (var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 <= 30.0

