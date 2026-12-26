from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is immediately subsequent to the grpid of v1"""
    return var_bindings["v1"]["grpid"] + 1 == var_bindings["v2"]["grpid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in both v1 and v2 are sufficiently small"""
    return (var_bindings["v1"]["speed"] <= 0.0) and (var_bindings["v2"]["speed"] <= 0.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the directions recorded in v1 and v2, accounting for wraparound at 360 degrees, is within a small acceptable range"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360.0 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 15.0

