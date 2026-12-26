from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same vehicle"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 are consecutive records of that vehicle in sequence"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v3 is sufficiently high"""
    return var_bindings["v3"]["speed"] >= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 does not differ from both the speed in v1 and the speed in v3 by more than a certain threshold"""
    return (abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= 0.0) and (abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 0.0)

