from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1 and v2 are sufficiently close"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 5.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS positions of v1 and v2 are sufficiently close"""
    return pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2) <= 2.5e-05

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speeds in both v1 and v2 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 40.0) and (var_bindings["v2"]["speed"] >= 40.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute circular difference between the directions recorded in v1 and v2 is within a certain angular tolerance"""
    return abs((((var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) + 180) % 360) - 180) <= 45.0

