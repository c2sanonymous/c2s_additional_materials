from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 within that taxi's context sequence"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v2 is later than the timestamp recorded in v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular difference between the directions recorded in v1 and v2 is sufficiently large"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) >= 90.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is lower than the speed recorded in v1 by at least a certain amount"""
    return var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"] >= 10.0

