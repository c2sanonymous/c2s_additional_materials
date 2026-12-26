from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has the immediately subsequent grpid after v1"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 occurs after v1 in time"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v2 are sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 0.0) and (var_bindings["v2"]["speed"] > 0.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the directions recorded in v1 and v2, accounting for wraparound at 360 degrees, does not exceed a physically plausible turning bound that becomes more restrictive as the average of the speeds recorded in v1 and v2 increases"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 3600.0 / ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2)

