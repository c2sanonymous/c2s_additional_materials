from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 reports a speed above a certain high threshold"""
    return var_bindings["v1"]["speed"] > 50.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 reports a speed below a certain very low threshold"""
    return var_bindings["v2"]["speed"] < 10.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the difference between the speed in v1 and the speed in v2 exceeds a certain large deceleration magnitude threshold"""
    return var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"] > 40.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions reported in v1 and v2 does not exceed a certain threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 45.0

