from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the consecutive context after v1 for their taxi"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has a later timestamp than v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp interval between v1 and v2 is sufficiently short"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in both v1 and v2 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 50.0) and (var_bindings["v2"]["speed"] >= 50.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute circular difference between the directions recorded in v1 and v2 is within a certain angular tolerance"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 45.0

