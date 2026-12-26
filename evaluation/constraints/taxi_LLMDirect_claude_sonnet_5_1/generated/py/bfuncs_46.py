from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is above a certain low threshold and below a certain high threshold"""
    return (var_bindings["v1"]["speed"] > 10.0) and (var_bindings["v1"]["speed"] < 100.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is above a certain low threshold and below a certain high threshold"""
    return (var_bindings["v2"]["speed"] > 10.0) and (var_bindings["v2"]["speed"] < 100.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speeds reported in v1 and v2 does not exceed a certain threshold"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 30.0

