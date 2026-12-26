from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 exceeds the speed reported in v2 by more than a certain threshold"""
    return var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"] > 5.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the magnitude of deceleration (computed as the difference between the speed in v1 and the speed in v2 divided by the time interval between them) does not exceed a certain maximum deceleration threshold"""
    return (var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 10.0

