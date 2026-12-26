from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the record of v2 occurs after that of v1 (v2.timestamp > v1.timestamp)"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed time from v1 to v2 is within a certain small time tolerance"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 60.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are not consecutive contexts of the same taxi (v2.grpid > v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] > (var_bindings["v1"]["grpid"] + 1)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v2.speed and v1.speed does not exceed a certain small speed difference threshold"""
    return abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= 105.0

