from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1 and v2 report speeds above a certain moderate threshold"""
    return (var_bindings["v1"]["speed"] >= 20.0) and (var_bindings["v2"]["speed"] >= 20.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions reported in v1 and v2 is below a certain small threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 15.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speeds reported in v1 and v2 does not exceed a certain threshold"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 10.0

