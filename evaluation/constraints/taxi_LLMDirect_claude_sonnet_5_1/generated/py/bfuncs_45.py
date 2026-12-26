from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1 and v2 report speeds above a certain moderate threshold"""
    return (var_bindings["v1"]["speed"] >= 20.0) and (var_bindings["v2"]["speed"] >= 20.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions reported in v1 and v2 is below a certain small threshold"""
    return abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) <= 10.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time interval between the timestamps of v1 and v2 is below a certain short duration threshold"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 2.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speeds reported in v1 and v2 does not exceed a certain threshold"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 15.0

