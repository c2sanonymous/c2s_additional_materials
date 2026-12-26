from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 exceeds the speed in v1 by a certain significant margin"""
    return var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"] >= 1.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2 and v1 is sufficiently large"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] >= 100.0

