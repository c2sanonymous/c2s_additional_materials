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
    return var_bindings["v1"]["speed"] > 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 reports a speed below a certain low threshold"""
    return var_bindings["v2"]["speed"] < 1.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time interval between the timestamps of v1 and v2 is not smaller than a certain minimum duration threshold"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] >= 2.0

